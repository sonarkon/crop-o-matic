# Crop-o-Matic

![Crop-o-Matic](og.png)

Turn comic pages into Instagram carousels. Load a page, lay frames over the panels, and export slides in Instagram's formats. Wide panels are cut into slides that swipe seamlessly.

**Try it: https://sonarkon.github.io/crop-o-matic/** (use "Try the demo page")

Everything runs in your browser. Your images are never uploaded.

## Features

- Aspect-locked frames: 4:5 portrait (1080×1350), 1:1 square, 1.91:1 landscape
- Wide panels: set Slides to 2, 3 … and the panel is cut into seamless carousel slides
- Mask crops: crop a panel freely; the rest of the frame is filled with the crop's edge colour, and the frame may reach beyond the page edge
- Whole-page slide as the last slide: border colour (auto or manual), size, and a crop box
- Live Instagram-style post preview that follows your selection
- Optional sharpening (unsharp mask) with a hold-to-compare button, applied to the preview and the exported slides
- Reorder panels by dragging, global slide numbers, 20-slide limit enforced
- Save and load projects (frames and settings, no image); swap in a higher-resolution source and the frames scale with it
- Remembers your last page in the browser. Files are only written when you click save.
- Save straight into a folder (Chrome, Edge, Arc, Brave), or download single files or a ZIP

## Use it

Open the hosted page, or run it locally:

```bash
python3 serve.py
```

Then open http://127.0.0.1:8765/. The optional helper saves slides into an `export/` folder next to the script in any browser. On macOS you can double-click `start.command`.

## Tips

- Low-resolution source? Upscale the whole page first (for example with Upscayl), then use "Swap source…" to keep your frames.
- The slide count of a new panel is the "Slides" setting next to "New panel".
- Arrow keys nudge the selected frame by 1 px (Shift: 10 px). Delete removes it.

## Credits and licence

MIT, see [LICENSE](LICENSE). The demo page is original artwork made for this project. Do not upload comics you have no rights to publish.
