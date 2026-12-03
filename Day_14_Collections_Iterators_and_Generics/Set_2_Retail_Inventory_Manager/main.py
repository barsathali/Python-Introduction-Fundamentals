from collections import deque
from dataclasses import dataclass
from functools import total_ordering
from typing import Generic, TypeVar

@total_ordering
@dataclass
class Product:
    sku: str
    name: str
    category: str
    quantity: int
    reorder_level: int
    def __eq__(self, other):
        if not isinstance(other, Product): return NotImplemented
        return self.sku == other.sku
    def __lt__(self, other):
        if not isinstance(other, Product): return NotImplemented
        return self.sku < other.sku

@dataclass
class Supplier:
    supplier_id: str
    name: str

T = TypeVar("T")
class Repository(Generic[T]):
    def __init__(self):
        self._items = {}
    def add(self, key: str, item: T):
        if key in self._items: raise ValueError(f"{key} already exists")
        self._items[key] = item
    def get(self, key: str) -> T:
        return self._items[key]
    def remove(self, key: str):
        del self._items[key]
    def all(self):
        return list(self._items.values())

class InventoryManager:
    def __init__(self):
        self.products = {}
        self.activity = deque(maxlen=10)
    def add(self, product):
        if product.sku in self.products: raise ValueError(f"SKU {product.sku} exists")
        self.products[product.sku] = product
        self.activity.append(f"ADD {product.sku}: {product.quantity}")
    def update(self, sku, quantity):
        product = self.products[sku]
        old = product.quantity
        product.quantity = quantity
        self.activity.append(f"UPDATE {sku}: {old} -> {quantity}")
    def remove(self, sku):
        product = self.products.pop(sku)
        self.activity.append(f"REMOVE {sku}: {product.quantity}")
    def low_stock(self):
        return [p for p in self.products.values() if p.quantity <= p.reorder_level]

def main():
    inventory = InventoryManager()
    sample = [
        Product("SKU-101","Keyboard","Electronics",18,8),
        Product("SKU-102","Mouse","Electronics",5,10),
        Product("SKU-103","Desk Chair","Furniture",12,4),
        Product("SKU-104","Notebook","Stationery",40,15),
        Product("SKU-105","Pen Set","Stationery",9,12),
        Product("SKU-106","Monitor","Electronics",7,5)
    ]
    for p in sample: inventory.add(p)
    inventory.update("SKU-102", 4)
    inventory.update("SKU-104", 35)
    inventory.remove("SKU-106")
    inventory.add(Product("SKU-107","Webcam","Electronics",3,6))

    print("Inventory by SKU:")
    for sku,p in sorted(inventory.products.items()):
        print(f"{sku}: {p.name}, {p.quantity} units")

    print("\nSorted products (category, quantity desc, name):")
    ordered = sorted(inventory.products.values(), key=lambda p: (p.category, -p.quantity, p.name))
    for p in ordered:
        print(f"{p.category} | {p.quantity:>2} | {p.name}")

    print("\nLow-stock products:")
    for p in sorted(inventory.low_stock(), key=lambda p: p.name):
        print(f"{p.sku}: {p.name} ({p.quantity}/{p.reorder_level})")

    print("\nRecent stock movements:")
    for movement in inventory.activity: print(movement)

    product_repo: Repository[Product] = Repository()
    supplier_repo: Repository[Supplier] = Repository()
    for p in inventory.products.values(): product_repo.add(p.sku, p)
    supplier_repo.add("SUP-01", Supplier("SUP-01", "North Star Supplies"))
    print(f"\nProduct repository count: {len(product_repo.all())}")
    print("Supplier repository:", supplier_repo.get("SUP-01").name)
    print("Product total_ordering check:", Product("SKU-A","","",0,0) < Product("SKU-B","","",0,0))

    a, b = 256, 256
    c, d = int("1000"), int("1000")
    print("\nInteger caching / identity example:")
    print(f"a == b: {a == b}; a is b: {a is b}")
    print(f"c == d: {c == d}; c is d: {c is d}")
    print("Use == for numeric value comparison; integer identity caching is implementation-dependent.")

if __name__ == "__main__":
    main()
