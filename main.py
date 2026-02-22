def calculate_total(items):
    total = 0
    for item in items:
        total += item['price'] * item['quantity']
    return round(total, 2)


def apply_discount(total, discount):
    """Apply a percentage discount to total. `discount` is percent (e.g. 10 for 10%)."""
    try:
        discount = float(discount)
    except Exception:
        return round(total, 2)
    if discount <= 0:
        return round(total, 2)
    discounted = total * (1 - discount / 100.0)
    return round(discounted, 2)


def apply_tax(total, tax_percent):
    """Apply tax percentage to a total and return rounded amount."""
    try:
        tax_percent = float(tax_percent)
    except Exception:
        return round(total, 2)
    if tax_percent <= 0:
        return round(total, 2)
    taxed = total * (1 + tax_percent / 100.0)
    return round(taxed, 2)


def get_sample_menu():
    return {
        1: {'name': 'Coffee', 'price': 3.50},
        2: {'name': 'Tea', 'price': 2.75},
        3: {'name': 'Sandwich', 'price': 5.50},
        4: {'name': 'Bagel', 'price': 2.00},
        5: {'name': 'Cake Slice', 'price': 4.00},
    }


def format_currency(value):
    return f"${value:,.2f}"


def build_items_from_choices(choices, menu):
    """choices: list of (menu_id, quantity) tuples"""
    items = []
    for mid, qty in choices:
        if mid in menu and qty > 0:
            items.append({'name': menu[mid]['name'], 'price': menu[mid]['price'], 'quantity': qty})
    return items


def print_receipt(items, subtotal, discount_pct, tax_pct, total):
    print('\n----- Receipt -----')
    for it in items:
        line_total = it['price'] * it['quantity']
        print(f"{it['quantity']} x {it['name']} @ {format_currency(it['price'])} = {format_currency(line_total)}")
    print('-------------------')
    print(f"Subtotal: {format_currency(subtotal)}")
    if discount_pct and float(discount_pct) > 0:
        print(f"Discount ({discount_pct}%): -{format_currency(subtotal - apply_discount(subtotal, discount_pct))}")
    print(f"Tax ({tax_pct}%): {format_currency(total - apply_discount(subtotal, discount_pct))}")
    print(f"Total: {format_currency(total)}")
    print('-------------------\n')


def interactive_order():
    menu = get_sample_menu()
    print('Welcome to the simple cafe!')
    print('Menu:')
    for mid, info in menu.items():
        print(f"{mid}. {info['name']} - {format_currency(info['price'])}")
    print('\nEnter orders as "id quantity" (e.g. "1 2"). Type "done" when finished.')

    choices = []
    while True:
        try:
            s = input('> ').strip()
        except EOFError:
            break
        if not s:
            continue
        if s.lower() in ('done', 'd', 'q', 'quit'):
            break
        parts = s.split()
        if len(parts) != 2:
            print('Please enter exactly two values: id and quantity')
            continue
        try:
            mid = int(parts[0])
            qty = int(parts[1])
        except ValueError:
            print('Invalid numbers, try again')
            continue
        if mid not in menu:
            print('No such menu item id')
            continue
        if qty <= 0:
            print('Quantity must be positive')
            continue
        choices.append((mid, qty))
        print(f"Added {qty} x {menu[mid]['name']}")

    items = build_items_from_choices(choices, menu)
    if not items:
        print('No items ordered.')
        return
    subtotal = calculate_total(items)
    try:
        discount_pct = float(input('Discount percent (0 for none): ').strip() or 0)
    except Exception:
        discount_pct = 0
    try:
        tax_pct = float(input('Tax percent (e.g. 5): ').strip() or 0)
    except Exception:
        tax_pct = 0

    discounted = apply_discount(subtotal, discount_pct)
    total = apply_tax(discounted, tax_pct)
    print_receipt(items, subtotal, discount_pct, tax_pct, total)


if __name__ == '__main__':
    interactive_order()
