"""Unit tests for the Calculator class."""

import unittest
import sys
import os

# Add parent directory to path to import calculator
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Test cases for Calculator class."""

    def setUp(self):
        """Set up test fixtures."""
        self.calc = Calculator()

    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        result = self.calc.add(5, 3)
        self.assertEqual(result, 8)

    def test_add_negative_numbers(self):
        """Test addition of negative numbers."""
        result = self.calc.add(-5, -3)
        self.assertEqual(result, -8)

    def test_add_mixed_numbers(self):
        """Test addition of positive and negative numbers."""
        result = self.calc.add(5, -3)
        self.assertEqual(result, 2)

    def test_add_zero(self):
        """Test addition with zero."""
        result = self.calc.add(5, 0)
        self.assertEqual(result, 5)

    def test_add_floats(self):
        """Test addition of floating point numbers."""
        result = self.calc.add(5.5, 3.2)
        self.assertAlmostEqual(result, 8.7, places=1)

    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        result = self.calc.subtract(10, 4)
        self.assertEqual(result, 6)

    def test_subtract_negative_numbers(self):
        """Test subtraction of negative numbers."""
        result = self.calc.subtract(-5, -3)
        self.assertEqual(result, -2)

    def test_subtract_mixed_numbers(self):
        """Test subtraction with mixed positive and negative numbers."""
        result = self.calc.subtract(5, -3)
        self.assertEqual(result, 8)

    def test_subtract_zero(self):
        """Test subtraction with zero."""
        result = self.calc.subtract(5, 0)
        self.assertEqual(result, 5)

    def test_subtract_floats(self):
        """Test subtraction of floating point numbers."""
        result = self.calc.subtract(10.5, 3.2)
        self.assertAlmostEqual(result, 7.3, places=1)

    def test_subtract_result_negative(self):
        """Test subtraction resulting in negative number."""
        result = self.calc.subtract(3, 10)
        self.assertEqual(result, -7)


if __name__ == '__main__':
    unittest.main()
