# Sprite Sheet to GIF · SheetLoop

**Turn a sprite sheet into a looping GIF.** One HTML file by [vbqu](https://github.com/vbqu).

![Ember, an original eight-frame jumping sprite exported by SheetLoop](Ember.gif)

[Download SheetLoop and source](https://github.com/vbqu/sprite-sheet-to-gif/archive/refs/heads/main.zip) · [MIT license](LICENSE)

## Try it in 30 seconds

1. Extract the ZIP and open **index.html** in a recent desktop browser.
2. Try the built-in Ember animation. Pause, click a frame or try ping-pong playback.
3. Drop your own PNG, WebP or JPEG sheet. Set columns and rows to match the grid.
4. Choose the first and last frame, speed and output scale. Click **Export GIF**.

![SheetLoop showing the original pixel animation, frame strip and export settings](preview.png)

For a 384 × 192 image containing 64 × 64 sprites, set **6 columns** and **3 rows**. To export only the middle row, select frames **7–12**. At 4× scale the result is 256 × 256 pixels.

## Optional Windows setup

Extract the entire archive and run **Install.cmd**. Confirm to copy the app into your profile and add a Start menu entry. The scripts are unsigned. Opening index.html directly works without installation.

To uninstall, remove both paths below.

- `%LOCALAPPDATA%\Programs\SheetLoop`
- `%APPDATA%\Microsoft\Windows\Start Menu\Programs\SheetLoop.cmd`

## How it works

The app reads frames left to right, then top to bottom. Ping-pong playback skips repeated endpoints. Scaling uses nearest-neighbor sampling. Everything runs in the browser, including palette generation and GIF compression. There are no runtime dependencies or uploads.

- Use a regular grid without margins or gaps. A horizontal strip of square frames is detected automatically.
- Use still images up to 32 MB, 32 megapixels and 16,384 pixels per side. The grid can contain up to 256 frames.
- GIF exports are limited to 2,048 pixels per side and 16 million pixels across the entire animation.
- GIF transparency is binary. Alpha below 128 becomes transparent. Each frame keeps up to 255 opaque colors. More complex frames use a reduced RGB palette.
- Timing is rounded to hundredths of a second. Individual GIF viewers may play at slightly different speeds.

## Tests

All app code lives in index.html. Tests require Python 3, Playwright and Pillow.

~~~sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
~~~

Set CHROMIUM to override the browser executable. The test runs offline, exports real files and reads them with Pillow. It refreshes preview.png and Ember.gif. The browser workflow was tested in Chromium on Linux. Native Windows setup has not been tested.

Code and original Ember artwork © 2026 vbqu · MIT
