"""Entry for the honest restart popup bounty.

Writes one line to /output/entry.txt, creating the
output directory first if it does not exist yet.
"""

from pathlib import Path

ENTRY_LINE = (
    "Restart required to update \u2014 your unsaved work "
    "has been promoted to a memory."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
