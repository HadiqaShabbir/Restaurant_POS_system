import unittest

from main import Cart, SalesDB


class CartTests(unittest.TestCase):
    def test_totals_with_discount_and_tax(self):
        cart = Cart()
        cart.change("Beef Ribs", 1)
        cart.change("Beer", 1)
        cart.discount_percent = 10
        self.assertEqual(cart.totals()["total"], 2039)

    def test_item_removed_at_zero(self):
        cart = Cart()
        cart.change("Soda", 1)
        cart.change("Soda", -1)
        self.assertEqual(cart.items, {})

    def test_order_is_saved(self):
        cart = Cart()
        cart.change("Fries", 2)
        db = SalesDB(":memory:")
        db.save(cart, "Cash", 1000)
        self.assertEqual(db.orders()[0][3], cart.totals()["total"])
        db.conn.close()


if __name__ == "__main__":
    unittest.main()
