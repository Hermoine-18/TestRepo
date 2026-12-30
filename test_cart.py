import unittest
from cart import add_product, apply_discount, calculate_total, shipping_fee


class CheckoutTests(unittest.TestCase):
    def test_multiple_units(self):
        items = [{"price": 100, "quantity": 3}, {"price": 50, "quantity": 2}]
        self.assertEqual(calculate_total(items), 400)

    def test_empty_cart(self):
        self.assertEqual(calculate_total([]), 0)

    def test_percentage_discount(self):
        self.assertAlmostEqual(apply_discount(250, 20), 200)

    def test_no_discount(self):
        self.assertAlmostEqual(apply_discount(250, 0), 250)

    def test_free_shipping_threshold(self):
        self.assertEqual(shipping_fee(500), 0)

    def test_shipping_below_threshold(self):
        self.assertEqual(shipping_fee(499), 40)

    def test_zero_quantity(self):
        cart = []
        accepted = add_product(cart, "Pen", 10, 0)
        self.assertEqual((accepted, cart), (False, []))

    def test_valid_quantity(self):
        cart = []
        self.assertTrue(add_product(cart, "Pen", 10, 2))
        self.assertEqual(cart, [{"name": "Pen", "price": 10, "quantity": 2}])


if __name__ == "__main__":
    unittest.main()
