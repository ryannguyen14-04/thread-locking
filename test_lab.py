import unittest
import locking


class TestLab(unittest.TestCase):
    def test_transfers(self):
        self.assertEqual(locking.stress(), (8000, [10000, 10000]))
        self.assertFalse(locking.Ledger().transfer(0, 1, 10001))
