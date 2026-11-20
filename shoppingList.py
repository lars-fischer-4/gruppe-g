"""Einkaufsliste anzeigen, abschliessen und exportieren (Stories 1.x)."""

NOTHING_TO_BUY = "Nichts nachzukaufen."

def get_shopping_items(products):
    """Return the products to buy, sorted by store and name (Story 1.1).

    A product is on the list if its quantity is below its minimum quantity.
    """
    items = [p for p in products if p["menge"] < p["mindestmenge"]]
    items.sort(key=lambda p: (p["bezugsort"].lower(), p["name"].lower()))
    return items


def item_cost(product):
    """Return the cost of buying the refill quantity of a product."""
    return round(product["nachkaufmenge"] * product["preis"], 2)


def build_shopping_lines(items, numbered=False):
    """Return the shopping list as text lines, grouped by store.

    Items must be sorted like get_shopping_items() returns them.
    """
    lines = []
    number = 0
    total = 0.0
    group_key = None
    subtotal = 0.0

    for product in items:
        key = product["bezugsort"].lower()
        if key != group_key:
            if group_key is not None:
                lines.append(f"  Zwischensumme: CHF {subtotal:.2f}")
                lines.append("")
            group_key = key
            subtotal = 0.0
            store = product["bezugsort"]
            lines.append(store[0].upper() + store[1:])

        number += 1
        cost = item_cost(product)
        subtotal += cost
        total += cost
        prefix = f"{number:>2}. " if numbered else "  "
        lines.append(
            f"{prefix}{product['name']}: {product['nachkaufmenge']} × "
            f"CHF {product['preis']:.2f} = CHF {cost:.2f}"
        )

    lines.append(f"  Zwischensumme: CHF {subtotal:.2f}")
    lines.append("")
    lines.append(f"Gesamtkosten: CHF {total:.2f}")
    return lines


def show_shopping_list(products):
    """Show the shopping list (Story 1.1)."""
    items = get_shopping_items(products)
    if not items:
        print(NOTHING_TO_BUY)
        return
    print("=== Einkaufsliste ===")
    for line in build_shopping_lines(items):
        print(line)
 
 
def complete_purchase(products):
    """Confirm the bought products (Story 1.2)."""
    print("TODO: Einkauf abschliessen")
 
 
def export_shopping_list(products):
    """Export the shopping list to einkaufsliste.txt (Story 1.3)."""
    print("TODO: Einkaufsliste exportieren")
 