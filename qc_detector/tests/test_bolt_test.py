"""dataset/bolt_test.py: reading the sheet and the empty template."""
from dataset.bolt_test import read_bolt_test, template_rows


def test_read_bolt_test(tmp_path):
    sheet = tmp_path / "bolt_test.csv"
    sheet.write_text("part_id,hole,fit\nC_23_1,1,1\nC_23_1,2,0\nC_23_1,3,\n")
    truth = read_bolt_test(sheet)
    assert truth == {("C_23_1", 1): True, ("C_23_1", 2): False}


def test_template_rows():
    rows = template_rows(diameter_tenths=23, n_coupons=2)
    assert len(rows) == 2 * 4
    assert rows[0] == ["C_23_1", "1", ""]
    assert rows[-1] == ["C_23_2", "4", ""]
