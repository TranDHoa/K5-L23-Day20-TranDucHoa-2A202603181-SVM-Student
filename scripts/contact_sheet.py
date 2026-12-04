
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw

root = Path("frames")

clips = sorted(
    p for p in root.iterdir()
    if p.is_dir()
)

if not clips:
    raise SystemExit("No clips found")

cols = 5
thumb_w = 256
thumb_h = 144
cell_h = 174

canvas = Image.new(
    "RGB",
    (cols * thumb_w, len(clips) * cell_h),
    "white"
)

draw = ImageDraw.Draw(canvas)

for row, clip in enumerate(clips):

    files = sorted(clip.glob("*.jpg"))

    if len(files) != 20:
        print(f"[WARNING] {clip.name}: {len(files)} frames")
        continue

    # Chọn 5 frame đại diện
    indices = [0, 5, 10, 15, 19]

    for col, idx in enumerate(indices):

        with Image.open(files[idx]) as im:

            thumb = ImageOps.contain(
                im.convert("RGB"),
                (thumb_w, thumb_h)
            )

        x = col * thumb_w
        y = row * cell_h

        canvas.paste(thumb, (x, y))

        draw.text(
            (x + 6, y + thumb_h + 4),
            f"{clip.name} | Frame {idx:02d}",
            fill="black"
        )

canvas.save("contact_sheet.jpg", quality=95)

print("Created contact_sheet.jpg")
