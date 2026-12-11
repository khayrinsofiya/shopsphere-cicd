import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from catalogue import cart_total, get_product, list_products  # noqa: E402


class CatalogueTests(unittest.TestCase):
    def test_cart_total(self):
        self.assertEqual(cart_total({1: 2, 2: 1}), 130.00)

    def test_filter_by_category(self):
        names = [p["name"] for p in list_products(category="electronics")]
        self.assertEqual(names, ["Wireless Mouse", "USB-C Charger"])

    def test_in_stock_only_hides_sold_out(self):
        self.assertNotIn(3, [p["id"] for p in list_products(in_stock_only=True)])

    def test_rejects_invalid_cart(self):
        for bad in ({}, {1: 0}, {3: 1}, {99: 1}, [1]):
            with self.subTest(cart=bad), self.assertRaises((ValueError, KeyError)):
                cart_total(bad)

    def test_unknown_product(self):
        with self.assertRaises(KeyError):
            get_product(404)


if __name__ == "__main__":
    unittest.main()
