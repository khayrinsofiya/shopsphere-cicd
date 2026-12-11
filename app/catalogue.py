"""ShopSphere product catalogue - business logic (no external dependencies)."""

PRODUCTS = [
    {"id": 1, "name": "Wireless Mouse", "category": "Electronics", "price_rm": 49.90, "stock": 120},
    {"id": 2, "name": "Cotton T-Shirt", "category": "Fashion", "price_rm": 29.00, "stock": 300},
    {"id": 3, "name": "Steel Water Bottle", "category": "Home", "price_rm": 35.50, "stock": 0},
    {"id": 4, "name": "USB-C Charger", "category": "Electronics", "price_rm": 59.00, "stock": 75},
]


def list_products(category=None, in_stock_only=False):
    items = PRODUCTS
    if category:
        items = [p for p in items if p["category"].lower() == category.lower()]
    if in_stock_only:
        items = [p for p in items if p["stock"] > 0]
    return items


def get_product(product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    raise KeyError(f"product {product_id} not found")


def cart_total(cart):
    """cart = {product_id: quantity}. Returns total in RM (2 d.p.)."""
    if not isinstance(cart, dict) or not cart:
        raise ValueError("cart must be a non-empty dict")
    total_sen = 0
    for pid, qty in cart.items():
        if type(qty) is not int or qty < 1:
            raise ValueError("quantity must be a positive integer")
        product = get_product(pid)
        if qty > product["stock"]:
            raise ValueError(f"not enough stock for {product['name']}")
        total_sen += round(product["price_rm"] * 100) * qty
    return round(total_sen / 100, 2)
