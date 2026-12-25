import os
from pathlib import Path

# One bowl, five minutes: a warm tuna melt instead of another cold tuna
# salad — cottage cheese melts into the sauce, pickle and chili crisp
# cut the richness, and the protein number lands last.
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
