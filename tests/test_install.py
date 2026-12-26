"""Synthetic profile tests: no live configuration, network or Electron."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("installer", ROOT/"install-themes.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root/"themes").mkdir()
        (self.root/"fonts").mkdir()
        self.settings = b'{"theme":"stock","nointro":false,"other":"preserve"}\n'
        (self.root/"settings.json").write_bytes(self.settings)
        (self.root/"themes/stock.json").write_bytes(b'{}')
    def tearDown(self):
        self.temp.cleanup()
    def assert_existing(self):
        self.assertEqual((self.root/"settings.json").read_bytes(),self.settings)
        self.assertEqual((self.root/"themes/stock.json").read_bytes(),b'{}')
    def test_read_only(self):
        m.run(self.root)
        self.assert_existing()
        for rel in m.ASSETS:
            self.assertFalse((self.root/rel).exists())
    def test_install_and_repeat(self):
        m.run(self.root, True)
        self.assert_existing()
        for rel, expected in m.ASSETS.items():
            self.assertEqual(m.digest((self.root/rel).read_bytes()),expected)
        m.run(self.root, True)
        self.assert_existing()
    def test_preexisting_conflict_stops_all_writes(self):
        conflicting = self.root/"themes/cyberpunk-2077-blackarch.json"
        conflicting.write_bytes(b'custom existing theme')
        with self.assertRaises(ValueError):
            m.run(self.root, True)
        self.assertEqual(conflicting.read_bytes(),b'custom existing theme')
        self.assertFalse((self.root/"themes/blackarch-ops.json").exists())
        self.assert_existing()
    def test_symlink_refused(self):
        (self.root/"themes/blackarch-ops.json").symlink_to(self.root/"themes/stock.json")
        with self.assertRaises(ValueError):
            m.run(self.root, True)
        self.assert_existing()
    def test_theme_structure_and_source(self):
        red=json.loads((ROOT/"themes/blackarch-ops.json").read_bytes())
        cp=json.loads((ROOT/"themes/cyberpunk-2077-blackarch.json").read_bytes())
        self.assertEqual(red["terminal"]["fontFamily"], cp["terminal"]["fontFamily"])
        self.assertTrue(cp["injectCSS"].startswith(red["injectCSS"]))
        self.assertIn("CYBERPUNK 2077",cp["injectCSS"])
        self.assertIn("BLACKARCH EDITION",cp["injectCSS"])
        self.assertEqual(cp["colors"]["yellow"],"#fcee0a")
        self.assertEqual((ROOT/"fonts/blackarch_ops_terminess_bold.woff2").read_bytes()[:4],b"wOF2")
    def test_bonus_preserves_red_theme_except_startup_css(self):
        red=json.loads((ROOT/"themes/blackarch-ops.json").read_bytes())
        bonus=json.loads((ROOT/"themes/blackarch-ops-edition.json").read_bytes())
        css=bonus.pop("injectCSS")
        red_css=red.pop("injectCSS")
        self.assertEqual(bonus,red)
        self.assertTrue(css.startswith(red_css))
        self.assertIn('content: "BLACKARCH OPS UI"',css)
        self.assertIn('content: "BLACKARCH EDITION"',css)

if __name__ == "__main__":
    unittest.main()
