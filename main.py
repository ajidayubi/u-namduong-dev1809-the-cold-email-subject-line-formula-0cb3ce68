"""Write the cold-email subject-line formula to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "Formula: [observed change] at [company] — [costly problem] in [metric]? "
    "Example: 12 new nurses at Mercy — why do 31% quit by month six?"
)


def main() -> None:
    # Gate: 1 to 280 UTF-8 characters; the brief caps the pair under 40 words.
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
