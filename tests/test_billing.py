from billing import round_up_kg


def test_round_up_kg():
    assert round_up_kg(2.3) == 3
    assert round_up_kg(0.2) == 1
    assert round_up_kg(4) == 4


from billing import chargeable_weight


def test_chargeable_weight():
    assert chargeable_weight(2, 40, 30, 20) == 5
    assert chargeable_weight(7.2, 10, 10, 10) == 8


from billing import parse_amount


def test_parse_amount():
    assert parse_amount("Rs 1,250") == 1250
    assert parse_amount(" 980 ") == 980

from billing import discount_percent


def test_discount_percent():
    assert discount_percent(4999) == 0
    assert discount_percent(5000) == 5
    assert discount_percent(19999) == 5
    assert discount_percent(20000) == 10


from billing import add_line


def test_add_line_creates_separate_lists():
    first = add_line("Parcel VPS1001", 100)
    second = add_line("Parcel VPS1002", 90)

    assert first == [{"description": "Parcel VPS1001", "amount": 100}]
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]
    assert first is not second

from billing import invoice_total


def test_invoice_total():
    assert invoice_total([
        {"amount": 3000},
        {"amount": 2500}
    ]) == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165
    }


def test_invoice_total_single_line():
    assert invoice_total([
        {"amount": 4000}
    ]) == {
        "subtotal": 4000,
        "discount": 0,
        "gst": 720,
        "total": 4720
    }


def test_invoice_total_empty():
    assert invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0
    }