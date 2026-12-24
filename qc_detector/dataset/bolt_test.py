"""For every hole, does a real M2 bolt go through? (1 = yes, 0 = no)

bolt_test.csv, one row per hole:
    part_id,hole,fit
    C_23_5,1,1
    C_23_5,2,0

Hole numbering, as in the station photo:
1 = top left, then clockwise (2 = top right, 3 = bottom right, 4 = bottom left).

Add empty rows to fill in, once per hole size (here 5 coupons with a 2.3 mm hole):
    python3 -m dataset.bolt_test --diameter 23 --coupons 5
"""
import argparse
import csv
from pathlib import Path

import config as cfg
from station.naming import coupon_id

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


def template_rows(diameter_tenths: int, n_coupons: int) -> list[list[str]]:
    """Empty rows for coupons C_23_1, C_23_2, ... with 4 holes each."""
    rows = []
    for number in range(1, n_coupons + 1):
        for hole in range(1, cfg.HOLES_PER_MOUNT + 1):
            rows.append([coupon_id(diameter_tenths, number), str(hole), ""])
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Add empty bolt test rows for one hole size.")
    parser.add_argument("--diameter", type=int, required=True,
                        help="hole diameter x10, e.g. 23 for 2.3 mm")
    parser.add_argument("--coupons", type=int, required=True)
    args = parser.parse_args()

    new_sheet = not cfg.BOLT_TEST_CSV.exists()
    with cfg.BOLT_TEST_CSV.open("a", newline="") as file:
        writer = csv.writer(file)
        if new_sheet:
            writer.writerow(COLUMNS)
        writer.writerows(template_rows(args.diameter, args.coupons))
    print(f"Added C_{args.diameter}_1 to C_{args.diameter}_{args.coupons}"
          f" to {cfg.BOLT_TEST_CSV.name}: fill in 'fit' with 1 or 0.")


if __name__ == "__main__":
    main()
