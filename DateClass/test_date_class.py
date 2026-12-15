import unittest
from date_class import Date
from unittest.mock import patch
 
 
class TestDateConstructorAndProperties(unittest.TestCase):
    def test_default_constructor(self):
        d = Date()
        self.assertEqual((d.month, d.day, d.year), (1, 1, 1900))
 
    def test_valid_constructor(self):
        d = Date(12, 25, 2021)
        self.assertEqual((d.month, d.day, d.year), (12, 25, 2021))
 
    def test_invalid_month_raises(self):
        with self.assertRaises(ValueError):
            Date(13, 1, 2021)
        with self.assertRaises(ValueError):
            Date(0, 1, 2021)
 
    def test_invalid_day_raises(self):
        with self.assertRaises(ValueError):
            Date(4, 31, 2021)
        with self.assertRaises(ValueError):
            Date(1, 0, 2021)
 
    def test_invalid_leap_day_raises(self):
        with self.assertRaises(ValueError):
            Date(2, 29, 2021)
 
    def test_valid_leap_day(self):
        self.assertEqual(Date(2, 29, 2020).day, 29)
 
    def test_properties_are_read_only(self):
        d = Date(12, 25, 2021)
        with self.assertRaises(AttributeError):
            d.month = 1
        with self.assertRaises(AttributeError):
            d.day = 1
        with self.assertRaises(AttributeError):
            d.year = 2000
 
 
class TestSetDate(unittest.TestCase):
    def test_valid_set_date(self):
        d = Date()
        d.set_date(7, 4, 2024)
        self.assertEqual((d.month, d.day, d.year), (7, 4, 2024))
 
    def test_invalid_set_date_raises(self):
        d = Date()
        with self.assertRaises(ValueError):
            d.set_date(2, 30, 2020)
 
    def test_original_unchanged_after_failed_set_date(self):
        d = Date(12, 25, 2021)
        with self.assertRaises(ValueError):
            d.set_date(13, 1, 2022)
        self.assertEqual((d.month, d.day, d.year), (12, 25, 2021))
 
 
class TestLeapYear(unittest.TestCase):
    def test_instance_leap_year(self):
        self.assertTrue(Date(1, 1, 2024).is_leap_year())
        self.assertFalse(Date(1, 1, 2023).is_leap_year())
 
    def test_static_leap_year(self):
        self.assertTrue(Date.is_year_leap(2000))
        self.assertFalse(Date.is_year_leap(1900))
        self.assertTrue(Date.is_year_leap(2024))
        self.assertFalse(Date.is_year_leap(2023))
 
 
class TestLastDay(unittest.TestCase):
    def test_instance_last_day(self):
        self.assertEqual(Date(4, 10, 2021).last_day(), 30)
        self.assertEqual(Date(12, 1, 2021).last_day(), 31)
        self.assertEqual(Date(2, 1, 2020).last_day(), 29)
        self.assertEqual(Date(2, 1, 2021).last_day(), 28)
 
    def test_static_last_day_of_month(self):
        self.assertEqual(Date.last_day_of_month(2, 2024), 29)
        self.assertEqual(Date.last_day_of_month(2, 2023), 28)
        self.assertEqual(Date.last_day_of_month(9, 2021), 30)
 
    def test_static_last_day_invalid_month_raises(self):
        with self.assertRaises(ValueError):
            Date.last_day_of_month(13, 2021)
 
 
class TestFormatting(unittest.TestCase):
    def setUp(self):
        self.d = Date(12, 25, 2021)
 
    def test_numeric_string(self):
        self.assertEqual(self.d.to_numeric_string(), "12/25/2021")
 
    def test_month_first_string(self):
        self.assertEqual(self.d.to_month_first_string(), "December 25, 2021")
 
    def test_day_first_string(self):
        self.assertEqual(self.d.to_day_first_string(), "25 December 2021")
 
    def test_single_digit_values_are_zero_padded(self):
        self.assertEqual(Date(3, 5, 2021).to_numeric_string(), "03/05/2021")
 
 
if __name__ == "__main__":
    unittest.main()

class TestSubtraction(unittest.TestCase):
    def test_positive_difference(self):
        self.assertEqual(Date(4, 18, 2014) - Date(4, 10, 2014), 8)

    def test_negative_difference(self):
        self.assertEqual(Date(4, 10, 2014) - Date(4, 18, 2014), -8)

    def test_equal_dates(self):
        self.assertEqual(Date(4, 18, 2014) - Date(4, 18, 2014), 0)

    def test_different_months(self):
        self.assertEqual(Date(3, 1, 2021) - Date(2, 1, 2021), 28)

    def test_different_years(self):
        self.assertEqual(Date(1, 1, 2022) - Date(1, 1, 2021), 365)

    def test_range_with_leap_day(self):
        self.assertEqual(Date(3, 1, 2020) - Date(2, 28, 2020), 2)
        self.assertEqual(Date(1, 1, 2021) - Date(1, 1, 2020), 366)

    def test_feb_2006_minus_nov_2003(self):
        self.assertEqual(Date(2, 2, 2006) - Date(11, 10, 2003), 815)

    def test_unsupported_operand_raises_type_error(self):
        with self.assertRaises(TypeError):
            Date(4, 18, 2014) - 5
        with self.assertRaises(TypeError):
            Date(4, 18, 2014) - "April 10, 2014"
class TestIncrement(unittest.TestCase):
    def check(self, start, expected):
        d = Date(*start)
        d.increment()
        self.assertEqual((d.month, d.day, d.year), expected)

    def test_normal(self):
        self.check((4, 18, 2018), (4, 19, 2018))

    def test_april_30_to_may_1(self):
        self.check((4, 30, 2021), (5, 1, 2021))

    def test_jan_31_to_feb_1(self):
        self.check((1, 31, 2021), (2, 1, 2021))

    def test_feb_28_to_mar_1_non_leap(self):
        self.check((2, 28, 2021), (3, 1, 2021))

    def test_feb_28_to_feb_29_leap(self):
        self.check((2, 28, 2020), (2, 29, 2020))

    def test_feb_29_to_mar_1(self):
        self.check((2, 29, 2020), (3, 1, 2020))

    def test_dec_31_to_jan_1(self):
        self.check((12, 31, 2021), (1, 1, 2022))

    def test_modifies_and_returns_same_object(self):
        test_date = Date(4, 18, 2018)
        returned_value = test_date.increment()
        self.assertIs(returned_value, test_date)
        self.assertEqual(test_date.day, 19)

class TestDecrement(unittest.TestCase):
    def check(self, start, expected):
        d = Date(*start)
        d.decrement()
        self.assertEqual((d.month, d.day, d.year), expected)

    def test_normal(self):
        self.check((4, 18, 2018), (4, 17, 2018))

    def test_may_1_to_april_30(self):
        self.check((5, 1, 2021), (4, 30, 2021))

    def test_mar_1_to_feb_28_non_leap(self):
        self.check((3, 1, 2021), (2, 28, 2021))

    def test_mar_1_to_feb_29_leap(self):
        self.check((3, 1, 2020), (2, 29, 2020))

    def test_jan_1_to_dec_31_previous_year(self):
        self.check((1, 1, 2022), (12, 31, 2021))

    def test_modifies_and_returns_same_object(self):
        test_date = Date(4, 18, 2018)
        returned_value = test_date.decrement()
        self.assertIs(returned_value, test_date)
        self.assertEqual(test_date.day, 17)


class TestStr(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(str(Date(4, 18, 2018)), "April 18, 2018")

    def test_single_digit_day(self):
        # Reuses the Part 1 month-first format, which zero-pads the day.
        self.assertEqual(str(Date(4, 5, 2018)), "April 05, 2018")

    def test_leap_day(self):
        self.assertEqual(str(Date(2, 29, 2020)), "February 29, 2020")

    def test_year_boundary(self):
        self.assertEqual(str(Date(12, 31, 2021)), "December 31, 2021")
        self.assertEqual(str(Date(1, 1, 2022)), "January 01, 2022")


class TestFromInput(unittest.TestCase):
    @patch("builtins.input", side_effect=["4", "18", "2018"])
    def test_valid_input(self, mock_input):
        result = Date.from_input()
        self.assertEqual((result.month, result.day, result.year), (4, 18, 2018))

    @patch("builtins.input", side_effect=["abc", "18", "2018"])
    def test_nonnumeric_input(self, mock_input):
        with self.assertRaises(ValueError):
            Date.from_input()

    @patch("builtins.input", side_effect=["13", "18", "2018"])
    def test_invalid_month(self, mock_input):
        with self.assertRaises(ValueError):
            Date.from_input()

    @patch("builtins.input", side_effect=["4", "31", "2018"])
    def test_invalid_day(self, mock_input):
        with self.assertRaises(ValueError):
            Date.from_input()

    @patch("builtins.input", side_effect=["2", "29", "2021"])
    def test_invalid_leap_day(self, mock_input):
        with self.assertRaises(ValueError):
            Date.from_input()


if __name__ == "__main__":
    unittest.main()
