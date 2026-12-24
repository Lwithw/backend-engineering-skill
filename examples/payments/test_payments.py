import os
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

from domain import InvalidPayment, KeyReused
from service import record_payment
from sqlite_store import SqliteStore


class PaymentTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = SqliteStore(os.path.join(folder.name, "test.db"))

    def pay(self, user="u1", key="k1", amount=500):
        return record_payment(self.store, user, key, amount)

    def test_retry_returns_same_payment(self):
        self.assertEqual(self.pay(), self.pay())
        self.assertEqual(self.store.count(), 1)

    def test_same_key_different_amount_is_rejected(self):
        self.pay()
        with self.assertRaises(KeyReused):
            self.pay(amount=900)
        self.assertEqual(self.store.count(), 1)

    def test_keys_are_separate_per_user(self):
        self.assertNotEqual(self.pay(user="u1"), self.pay(user="u2"))

    def test_invalid_amounts_are_rejected(self):
        for bad in (0, -1, 1.5, "500", True):
            with self.subTest(bad=bad), self.assertRaises(InvalidPayment):
                self.pay(amount=bad)
        self.assertEqual(self.store.count(), 0)

    def test_simultaneous_requests_create_one_payment(self):
        with ThreadPoolExecutor(max_workers=10) as pool:
            ids = list(pool.map(lambda _: self.pay(), range(50)))
        self.assertEqual(len(set(ids)), 1)
        self.assertEqual(self.store.count(), 1)


if __name__ == "__main__":
    unittest.main()
