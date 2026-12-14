from billing import round_up_kg


def test_round_up_kg():
    assert round_up_kg(2.3) == 3
    assert round_up_kg(0.2) == 1
    assert round_up_kg(4) == 4