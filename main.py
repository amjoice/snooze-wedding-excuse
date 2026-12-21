import os
from pathlib import Path

PLEA = "Five more minutes, please"
CEREMONY = "my pillow just proposed, my blanket said yes"
ACCUSATION = "you're crashing the wedding"
LINE = f"{PLEA} \u2014 {CEREMONY}, and {ACCUSATION}."


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    write_entry()
