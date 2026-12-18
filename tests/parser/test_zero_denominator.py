import pytest

from ingredient_parser import parse_ingredient


class TestZeroDenominator:
    @pytest.mark.parametrize(
        ("sentence", "quantity"),
        [
            ("1/0 cup flour", "1/0"),
            ("0/0 cup flour", "0/0"),
            ("1 1/0 cup flour", "1 1/0"),
            ("1-1/0 cup flour", "1-1/0"),
        ],
    )
    def test_zero_denominator_fraction(self, sentence, quantity):
        """
        Test that a fraction with a zero denominator does not raise a
        ZeroDivisionError and the quantity is kept as a string.
        """
        parsed = parse_ingredient(sentence)
        assert parsed.name[0].text == "flour"
        assert parsed.amount[0].quantity == quantity
        assert parsed.amount[0].quantity_max == quantity
        assert not parsed.amount[0].RANGE
