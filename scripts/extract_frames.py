
from pathlib import Path
import csv
import cv2

# Thay bằng mã nhóm thực tế
TEAM = "teamA"

RAW_DIR = Path("raw")
OUTPUT_DIR = Path("frames")

TARGET_FPS = 5
TARGET_WIDTH = 1280
TARGET_FRAMES = 20

OUTPUT_DIR.mkdir(exist_ok=True)

with open("sources.csv", encoding="utf-8-sig") as f:
    sources = list(csv.DictReader(f))

errors = []
total = 0

for i in range(1, 11):

    clip_id = f"c{i:02d}"
    video_path = RAW_DIR / f"v{i:02d}.mp4"

    source = next(
        (r for r in sources if r["clip_id"] == clip_id),
        None
    )

    if not source or not all(
        source.get(k, "").strip()
        for k in [
            "source_type",
            "url_or_owner",
            "licence_or_consent",
            "start_time"
        ]
    ):
        errors.append(f"{clip_id}: Missing source metadata")
        continue

    if not video_path.exists():
        errors.append(f"{video_path.name}: Missing video")
        continue

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        errors.append(f"{clip_id}: Cannot open video")
        cap.release()
        continue

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps < TARGET_FPS:
        errors.append(f"{clip_id}: Invalid source FPS {fps}")
        cap.release()
        continue

    duration = frame_count / fps

    print(f"\nProcessing {video_path.name}")
    print(f"Original FPS: {fps:.2f}")
    print(f"Duration: {duration:.2f}s")

    # Lấy ảnh tại 0s, 0.2s, 0.4s,..., 3.8s
    target_indices = [
        round(j * fps / TARGET_FPS)
        for j in range(TARGET_FRAMES)
    ]

    target_set = set(target_indices)
    captured = {}

    frame_idx = 0

    while frame_idx <= target_indices[-1]:

        ret, frame = cap.read()

        if not ret:
            break

        if frame_idx in target_set:

            h, w = frame.shape[:2]
            new_height = round(h * TARGET_WIDTH / w)

            resized = cv2.resize(
                frame,
                (TARGET_WIDTH, new_height),
                interpolation=(
                    cv2.INTER_AREA if w > TARGET_WIDTH
                    else cv2.INTER_LINEAR
                )
            )

            captured[frame_idx] = resized

        frame_idx += 1

    cap.release()

    if len(captured) != TARGET_FRAMES:
        errors.append(
            f"{clip_id}: Only {len(captured)} frames available"
        )
        continue

    output_folder = OUTPUT_DIR / clip_id
    output_folder.mkdir(exist_ok=True)

    if list(output_folder.glob("*.jpg")):
        errors.append(
            f"{clip_id}: Output already contains JPG files"
        )
        continue

    saved = 0

    for j, idx in enumerate(target_indices, start=1):

        filename = (
            f"{TEAM}_{clip_id}_{j:03d}.jpg"
        )

        output_path = output_folder / filename

        success = cv2.imwrite(
            str(output_path),
            captured[idx],
            [cv2.IMWRITE_JPEG_QUALITY, 95]
        )

        if success:
            saved += 1

    total += saved

    if saved != TARGET_FRAMES:
        errors.append(f"{clip_id}: Saved only {saved} images")

    print(f"[OK] {clip_id}: {saved} frames")

print("\n" + "=" * 45)
print(f"NEW FRAMES EXTRACTED: {total}")

for error in errors:
    print("[CHECK]", error)

print("=" * 45)
