"""Write this printer's one-line excuse to the make.fun output folder."""

import os

LINE = (
    "I jammed on page 47 of your 48-page thesis at 3:12 a.m. because "
    "my cyan's been 'empty' since March — even I deserve a dramatic ending."
)


def main() -> None:
    line = LINE.strip()
    # Gate guard: exactly one line, 1-160 characters, never blank.
    assert line and "\n" not in line and len(line) <= 160, len(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
