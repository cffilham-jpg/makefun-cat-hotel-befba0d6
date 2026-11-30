"""Write and validate one cat's hotel review of its human.
The concierge's stolen sunbeam gives one feline image a compact twist.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Two stars: the concierge moved my sunbeam."
CHAR_LIMIT = 159


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-cat-hotel-befba0d6-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt differs from the selected review")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("review length must be between 1 and 159 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("review contains a line break")
    if text.endswith("\n"):
        raise ValueError("review has a trailing newline")
    if text != text.strip():
        raise ValueError("review has whitespace at the beginning or end")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
