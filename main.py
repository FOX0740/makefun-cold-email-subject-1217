"""Write the cold-email subject-line formula entry."""

import os
from pathlib import Path


ENTRY = (
    "Formula: [Name], saw [specific trigger]; [measurable result] "
    "for [peer company] in [timeframe]?\n"
    "Example: Maya, saw you're hiring hygienists; 31% fewer no-shows "
    "for Lakeside Dental in 30 days?"
)


def main() -> None:
    # Gate: 1-280 characters; brief: under 40 words in total.
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
