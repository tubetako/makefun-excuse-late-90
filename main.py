import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = "Sorry I'm late — my alarm and I are in couples therapy, and today it chose silence as its love language."


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    entry = ENTRY
    assert len(entry) <= MAX_CHARS
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
