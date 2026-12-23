import unittest
from expense import split_bill, split_unequally

class TestExpense(unittest.TestCase):

    def test_split_bill_equal(self):
        self.assertEqual(split_bill(100, 4), [25, 25, 25, 25])
        self.assertEqual(split_bill(99, 3), [33.0, 33.0, 33.0])

    def test_split_unequally(self):
        self.assertEqual(split_unequally(100, [50, 30, 20]), [50, 30, 20])
        self.assertEqual(split_unequally(200, [10, 40, 50]), [20, 80, 100])

    def test_zero_participants(self):
        with self.assertRaises(ValueError):
            split_bill(100, 0)
        with self.assertRaises(ValueError):
            split_bill(100, -5)

    def test_negative_expense(self):
        with self.assertRaises(ValueError):
            split_bill(-100, 3)
        with self.assertRaises(ValueError):
            split_unequally(-100, [10, 90])

    def test_invalid_percentage_totals(self):
        with self.assertRaises(ValueError):
            split_unequally(100, [50, 30])  # Sum is 80
        with self.assertRaises(ValueError):
            split_unequally(100, [50, 30, -20])  # Negative percentage

if __name__ == '__main__':
    unittest.main()
