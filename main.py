import os
from pathlib import Path

LINE = (
    "— because I never committed DEMO_MODE=1, my laptop runs on Jakarta "
    "time with Tuesday's cached login, and production got UTC plus the "
    "CEO double-clicking Pay at 03:07."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
