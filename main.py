import os
from pathlib import Path

ENTRY = (
    "For 187 afternoons my AI coworker covered my 3 p.m. nap; "
    "today Marta tucked a blanket over my monitor and shushed me."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return Path("/output/entry.txt")
    if configured.endswith(".txt"):
        return Path(configured)
    return Path(configured) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
