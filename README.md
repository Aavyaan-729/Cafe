# Simple Cafe CLI

A minimal command-line cafe script for ordering items, applying discounts and tax, and printing a receipt.

Files
- [python/cafe.py](python/cafe.py): main CLI and helper functions.

Requirements
- Python 3.8+

Quick start
1. Open a terminal and change to the `python/` folder:

```bash
cd python
python cafe.py
```

2. Interact with the app:
- Enter orders as `id quantity` (e.g. `1 2`).
- Type `done` to finish ordering.
- Enter discount and tax percentages when prompted.

Non-interactive test example

You can run a small Python snippet to exercise the functions (from the `python/` folder):

```python
import cafe
items = [
	{'name':'Coffee','price':3.50,'quantity':2},
	{'name':'Bagel','price':2.00,'quantity':1},
]
subtotal = cafe.calculate_total(items)
discounted = cafe.apply_discount(subtotal, 10)
total = cafe.apply_tax(discounted, 5)
print(subtotal, discounted, total)
```

Next steps
- Add unit tests and a small CI workflow if desired.
- Extend the menu or persist orders.

License
- MIT / feel free to adapt.
