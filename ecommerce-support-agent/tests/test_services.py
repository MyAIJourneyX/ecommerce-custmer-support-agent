import unittest

from app import knowledge, services


class Rules(unittest.TestCase):
    def setUp(self):
        services.ORDERS = services.sample_orders()

    def test_own_order(self):
        self.assertIn("delivered", services.order_status("cust-1", "a100"))

    def test_other_customers_order_is_hidden(self):
        self.assertEqual("No such order on this account.", services.order_status("cust-1", "A200"))
        self.assertIn("No such order", services.refund("cust-1", "A200"))

    def test_refund_only_once(self):
        self.assertIn("submitted", services.refund("cust-1", "A100"))
        self.assertIn("already", services.refund("cust-1", "A100"))

    def test_refund_limit(self):
        self.assertIn("over the refund limit", services.refund("cust-1", "A300"))
        self.assertFalse(services.ORDERS["A300"]["refunded"])

    def test_policy_search(self):
        self.assertIn("30 days", knowledge.search("What is the returns policy?"))


if __name__ == "__main__":
    unittest.main()
