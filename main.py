"""Write the one-sentence noodle upgrade to /output/entry.txt."""

import os

ENTRY = (
    "Render chicken skin into golden chiyu, bloom the seasoning in the "
    "sizzling fat, crown the steaming bowl with crackling shards so the "
    "broth tastes slow-simmered and bites snap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
