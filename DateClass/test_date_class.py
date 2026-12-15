import unittest
from date_class import Date




class TestDateConstructorAndProperties(unittest.TestCase):
    def test_default_constructor(self):
        d = Date()
        self.assertEqual((d.month, d.day, d.year), (1, 1, 1900))

    def test_valid_constructor(self):
        d = Date(12, 25, 2021)
        self.assertEqual((d.month, d.day, d.year), (12, 25, 2021))
   