import os
from pathlib import Path

# Chosen over the sneezing-dog draft: warmth is judged first, so this
# speaks directly to the stranger, then adds wit with the delicious
# food they have not met yet.
ENTRY = (
    "Hey, stranger \u2014 your future self is already bragging about how "
    "you got through today, probably while eating something delicious "
    "you haven't met yet."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
