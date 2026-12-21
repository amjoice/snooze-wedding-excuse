import os
from pathlib import Path

LINE = "Five more minutes, please \u2014 my pillow just proposed, my blanket said yes, and you're crashing the wedding."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
