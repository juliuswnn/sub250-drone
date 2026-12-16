"""The truth: for every hole, does a real M2 bolt go through? (1 = yes, 0 = no)

bolt_test.csv, one row per hole:
    part_id,hole,fit
    h017,1,1
    h017,2,0

Hole numbering, with the coupon in the mold (arm stub pointing right):
1 = top left, then clockwise (2 = top right, 3 = bottom right, 4 = bottom left).

Make an empty sheet to fill in:
    python3 -m dataset.bolt_test --coupons 37
"""
import argparse
import csv
from pathlib import Path

import config as cfg

COLUMNS = ("part_id", "hole", "fit")


def read_bolt_test(path: Path) -> dict[tuple[str, int], bool]:
    """(part_id, hole) -> True if the bolt fits. Empty 'fit' cells are skipped."""
    truth = {}
    with path.open(newline="") as file:
        for row in csv.DictReader(file):
            if row["fit"].strip() == "":
                continue
            key = (row["part_id"], int(row["hole"]))
            truth[key] = row["fit"].strip() == "1"
    return truth


def template_rows(n_coupons: int) -> list[list[str]]:
    """Empty rows for coupons h001, h002, ... with 4 holes each."""
    rows = []
    for number in range(1, n_coupons + 1):
        for hole in range(1, cfg.HOLES_PER_MOUNT + 1):
            rows.append([f"h{number:03d}", str(hole), ""])
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Write an empty bolt test sheet.")
    parser.add_argument("--coupons", type=int, required=True)
    args = parser.parse_args()

    if cfg.BOLT_TEST_CSV.exists():
        raise SystemExit(f"{cfg.BOLT_TEST_CSV.name} already exists, not overwriting it.")
    with cfg.BOLT_TEST_CSV.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(COLUMNS)
        writer.writerows(template_rows(args.coupons))
    print(f"Wrote {cfg.BOLT_TEST_CSV}: fill in 'fit' with 1 or 0.")


if __name__ == "__main__":
    main()
