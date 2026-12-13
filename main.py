import os
from pathlib import Path

ENTRY = "The tongue came pre-installed for eating, yet bites itself monthly and acts like I betrayed it: ★★☆☆☆"
assert 1 <= len(ENTRY) <= 180

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
