"""Market emoji entry: verify the file holds exactly one emoji glyph, nothing else."""

import json
import os

GLslug = "one-emoji-market"


def read_glyph():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as fh:
        data = fh.read()
    return data.decode("utf-8").strip()


def is_emoji(ch):
    code = ord(ch)
    return (
        0x1F300 <= code <= 0x1FAFF
        or 0x2600 <= code <= 0x27BF
        or 0x2B00 <= code <= 0x2BFF
        or code in (0x2764, 0x2B50)
    )


def classify(line):
    glyphs = [ch for ch in line if is_emoji(ch)]
    others = [ch for ch in line if not is_emoji(ch) and not ch.isspace()]
    status = "valid" if len(glyphs) == 1 and not others else "invalid"
    return {"glyph_count": len(glyphs), "stray_chars": "".join(others), "status": status}


def deliver(line):
    out_root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_root, exist_ok=True)
    path = os.path.join(out_root, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


if __name__ == "__main__":
    staged = read_glyph()
    summary = classify(staged)
    summary["slug"] = GLslug
    summary["glyph"] = next((ch for ch in staged if is_emoji(ch)), "")
    summary["chars"] = len(staged)
    summary["wrote"] = bool(deliver(staged))
    print(json.dumps(summary))
