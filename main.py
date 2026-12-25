"""One bowl, five minutes: best high-protein snack.

A warm tuna melt instead of another cold tuna salad — cottage cheese
melts into the sauce, pickle and chili crisp cut the richness, and the
protein number lands last. Tuna, egg and cottage cheese stack three
cheap protein sources to about 44g with no protein powder. The line is
174 characters, inside the 180-character limit, and names the method,
the ingredients, the protein count and the time in one breath.
"""

import os
from pathlib import Path

LINE = (
    "Microwave tuna mashed with cottage cheese and mustard for 60 seconds, "
    "stir in a chopped boiled egg, pickle and chili crisp: a bubbling "
    "tuna-melt bowl, 44g protein, 4 minutes."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
