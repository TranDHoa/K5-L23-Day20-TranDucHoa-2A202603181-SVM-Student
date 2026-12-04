
from pathlib import Path
from PIL import Image
import hashlib

root = Path("frames")
issues = []
seen = {}
total = 0

for i in range(1, 11):

    clip = f"c{i:02d}"
    files = sorted((root / clip).glob("*.jpg"))

    print(f"{clip}: {len(files)} frames")
    total += len(files)

    if len(files) != 20:
        issues.append(f"{clip}: Expected 20 frames")

    for idx, path in enumerate(files, start=1):

        if not path.name.endswith(
            f"_{clip}_{idx:03d}.jpg"
        ):
            issues.append(f"Invalid filename: {path}")

        try:
            with Image.open(path) as im:

                if im.width != 1280:
                    issues.append(
                        f"Invalid width: {path}"
                    )

                digest = hashlib.sha256(
                    im.convert("RGB").tobytes()
                ).hexdigest()

                if digest in seen:
                    issues.append(
                        f"Duplicate: {path} / {seen[digest]}"
                    )
                else:
                    seen[digest] = path

        except Exception as e:
            issues.append(f"Broken image: {path}: {e}")

print("\nTOTAL FRAMES:", total)
print("ISSUES:", len(issues))

for issue in issues:
    print("[ISSUE]", issue)

print("RESULT:", "PASS" if not issues else "CHECK")
