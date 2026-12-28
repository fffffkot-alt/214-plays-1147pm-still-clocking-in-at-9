"""Write the one-line entry to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The file holds exactly one line (1-200 characters) plus a trailing newline.
"""

import os
from pathlib import Path

LINE = "'Fast Car' by Tracy Chapman: 214 plays since March, mostly at 11:47 p.m. in a parked car, because the last verse lets me quit a job I still clock into at 9."


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
