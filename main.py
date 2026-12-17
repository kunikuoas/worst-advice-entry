"""Write the worst-advice one-liner to /output/entry.txt."""

import os

LINE = (
    "My uncle said 'never trust a man with a map,' so I followed a "
    "confident goose for three miles and it billed me in breadcrumbs."
)

# Why this line works:
# - The advice sounds folksy and wise for exactly half a second.
# - Following it literally is the confession: a goose replaced the map.
# - "Confident" is the goose's whole qualification, and it was enough.
# - The bill in breadcrumbs lands the cost without explaining the trip.
# - Three miles makes it a commitment, not a momentary lapse.
# - It stays one line and under the 140-character gate with room to spare.


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
