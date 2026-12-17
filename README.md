# Crop-o-Matic

![Crop-o-Matic](og.png)

Turn comic pages into Instagram carousels. Load a page, lay frames over the panels, and export slides in Instagram's formats. Wide panels are cut into slides that swipe seamlessly.

**Try it: https://sonarkon.github.io/crop-o-matic/** (use "Try the demo page")

Everything runs in your browser. Your images are never uploaded.

## Features

- Aspect-locked frames: 4:5 portrait (1080×1350), 1:1 square, 1.91:1 landscape
- Wide panels: set Slides to 2, 3 … and the panel is cut into seamless carousel slides
- Mask crops: crop a panel freely; the rest of the frame is filled with the crop's edge colour, and the frame may reach beyond the page edge
- Whole-page slide that you can place anywhere in the carousel (drag or ↑↓): border colour (auto or manual), size, and a crop box
- Live Instagram-style post preview that follows your selection
- Optional sharpening (unsharp mask) with a hold-to-compare button, applied to the preview and the exported slides
- Reorder panels by dragging, global slide numbers, 20-slide limit enforced
- Save and load projects (frames and settings, no image); swap in a higher-resolution source and the frames scale with it
- Remembers your last page in the browser. Files are only written when you click save.
- Save straight into a folder (Chrome, Edge, Arc, Brave), or download single files or a ZIP

## Use it

The local helper is optional. Pick what suits you:

- **Hosted page:** open https://sonarkon.github.io/crop-o-matic/. Nothing to install.
- **Open `index.html` directly** (double-click, `file://`): everything works except the demo button, and browser storage may be limited.
- **With the helper:** `python3 serve.py`, then open http://127.0.0.1:8765/. On macOS you can double-click `start.command`.

| | Hosted or `file://` | With `serve.py` |
|---|---|---|
| Edit, preview, sharpen, save/load projects | yes | yes |
| ZIP or single-file download | yes | yes |
| Save into a folder | Chrome, Edge, Arc, Brave ("Choose folder…") | any browser, into `export/` next to the script, no dialog |
| Demo page button | hosted only | yes |

Use the helper if you work in Safari or Firefox, or want slides saved without any folder dialog or download prompts.

## Tips

- Low-resolution source? Upscale the whole page first (for example with Upscayl), then use "Swap source…" to keep your frames.
- The slide count of a new panel is the "Slides" setting next to "New panel".
- Arrow keys nudge the selected frame by 1 px (Shift: 10 px). Delete removes it.

## Credits and licence

MIT, see [LICENSE](LICENSE). The demo page is original artwork made for this project. Do not upload comics you have no rights to publish.
