from pathlib import Path
import sys

count = int(sys.argv[1])
root = Path("payload")
root.mkdir(exist_ok=True)

for path in root.rglob("file_*.txt"):
    path.unlink()

for index in range(count):
    folder = root / f"group_{index // 500:03d}"
    folder.mkdir(parents=True, exist_ok=True)

    path = folder / f"file_{index:05d}.txt"
    path.write_text(f"test file {index}\n", encoding="utf-8")

print(f"Generated {count:,} payload files")
