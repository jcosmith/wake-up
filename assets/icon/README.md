# App icon

Original stopwatch + coffee bean icon in the app's coffee-brown palette.

- `full.svg` – full-bleed icon (iOS, legacy Android, web). `app_icon_1024.png` is its 1024px render.
- `foreground.svg` – Android adaptive-icon foreground (background colour `#5E3D2A`).
- `maskable.svg` – web maskable icon.

To regenerate all platform icons after editing the design (run from this folder's parent with Node + Playwright and Python + Pillow):

```sh
cd assets/icon
python3 gen.py              # writes the SVGs
node render.js              # renders full/foreground/maskable PNGs
python3 export.py ../.. .   # writes Android, iOS and web icons
```
