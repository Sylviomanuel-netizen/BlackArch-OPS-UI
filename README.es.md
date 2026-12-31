![Banner del proyecto BlackArch OPS UI](assets/blackarch-ops-ui-cyberpunk-banner.png)

# BlackArch OPS UI

**BLACKARCH OPS | Investigación y desarrollo**

[English](README.md) · [Perfil en GitHub](https://github.com/Sylviomanuel-netizen)

Colección independiente de temas para eDEX-UI 2.2.8 en Linux, con tres diseños coordinados. El instalador recomendado no modifica el AppImage, app.asar, la configuración del escritorio ni la red.

## Ediciones

| Edición | Archivo | Diseño |
|---|---|---|
| Red OPS | [blackarch-ops.json](themes/blackarch-ops.json) | Tema original, negro mate, rojo carmesí y Terminess Bold |
| BONUS — BlackArch Edition | [blackarch-ops-edition.json](themes/blackarch-ops-edition.json) | Interfaz Red OPS intacta con el título BLACKARCH OPS UI / BLACKARCH EDITION al iniciar |
| Cyberpunk 2077 | [cyberpunk-2077-blackarch.json](themes/cyberpunk-2077-blackarch.json) | Misma base, detalles amarillos y título personalizado de inicio por CSS |

## Instalación

Necesitas una instalación previa de eDEX-UI 2.2.8 y Python 3.9 o superior. Guarda el trabajo de la terminal y cierra la aplicación.

```bash
python3 install-themes.py
python3 install-themes.py --apply
```

La primera ejecución solamente comprueba los archivos. La segunda añade los recursos faltantes, sin sobrescribir archivos existentes ni cambiar `settings.json`.

Abre eDEX, pulsa **Ctrl+Shift+S**, selecciona el tema deseado, guarda y reinicia. La animación inicial debe estar habilitada para ver el título Cyberpunk.

## Capturas y pruebas

Consulta la [galería](screenshots/README.md). El banner es ilustración promocional, no una captura de ejecución.

```bash
sha256sum -c SHA256SUMS
python3 -m unittest discover -s tests -v
```

Las pruebas usan perfiles sintéticos temporales; la validación nativa de Cyberpunk y la edición bonus sigue pendiente. Consulta la [documentación](docs/installation.md), la [procedencia](docs/verification.md) y los [avisos de licencia](NOTICE.md).

Proyecto independiente inspirado en BlackArch y Cyberpunk, basado en el formato de temas de [eDEX-UI](https://github.com/GitSquared/edex-ui). No hay afiliación oficial.
