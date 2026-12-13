"""One-line product review of being human.

Writes a single-sentence review (25 words or fewer, closing with a
star rating) to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "Subscription includes 2 knees expiring at 40, a brain buffering "
    "mid-sentence, and teeth sold separately at Aspen Dental for $6,400: ★☆☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
