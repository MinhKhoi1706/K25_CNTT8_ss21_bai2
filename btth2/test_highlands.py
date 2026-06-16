import unittest

from pos_logic import (
    calculate_total,
    add_to_order,
    InvalidQuantityError
)


class TestHighlandsPOS(unittest.TestCase):
    """
    Test Highlands POS functions.
    """

    def test_calculate_total(self):
        """
        Test total calculation.
        """

        mock_order = [
            {
                "code": "P1",
                "quantity": 2
            },
            {
                "code": "F1",
                "quantity": 1
            }
        ]

        result = calculate_total(mock_order)

        self.assertEqual(
            result,
            125000
        )

    def test_invalid_quantity(self):
        """
        Test invalid quantity.
        """

        with self.assertRaises(
            InvalidQuantityError
        ):
            add_to_order(
                [],
                "P1",
                -1
            )


if __name__ == "__main__":
    unittest.main()
