import unittest
from app import forecast, backtest
class Tests(unittest.TestCase):
    def test_forecast(self): self.assertEqual(forecast([1,2,3]),2)
    def test_backtest(self): self.assertEqual(backtest([1,2,3,4],2),1.5)
    def test_invalid(self):
        with self.assertRaises(ValueError): forecast([1])
