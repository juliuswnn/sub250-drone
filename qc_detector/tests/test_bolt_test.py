"""dataset/bolt_test.py: reading the sheet and the empty template."""
from dataset.bolt_test import read_bolt_test, template_rows


def test_read_bolt_test(tmp_path):
    sheet = tmp_path / "bolt_test.csv"
    sheet.write_text("part_id,hole,fit,nominal_mm\nh001,1,1,2.4\nh001,2,0,2.4\nh001,3,,2.4\n")
    truth = read_bolt_test(sheet)
    assert truth == {("h001", 1): True, ("h001", 2): False}     # empty cell skipped


def test_template_rows():
    rows = template_rows(n_coupons=2)
    assert len(rows) == 2 * 4
    assert rows[0] == ["h001", "1", ""]
    assert rows[-1] == ["h002", "4", ""]
