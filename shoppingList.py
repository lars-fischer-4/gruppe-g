"""Einkaufsliste anzeigen, abschliessen und exportieren (Stories 1.x)."""

from validation import is_cancel

SHOPPING_FILE = "einkaufsliste.txt"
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


def parse_selection(text, count):
    """Return the chosen list numbers (1-based) or raise ValueError.

    Accepts "alle" or numbers separated by commas, e.g. "1,3".
    """
    text = text.strip().lower()
    if text == "alle":
        return list(range(1, count + 1))
    numbers = []
    for part in text.split(","):
        part = part.strip()
        if not part.isdigit():
            raise ValueError(f"«{part}» ist keine gültige Nummer.")
        number = int(part)
        if number < 1 or number > count:
            raise ValueError(f"Nummer {number} ist nicht in der Liste (1 bis {count}).")
        if number not in numbers:
            numbers.append(number)
    return numbers


def complete_purchase(products):
    """Confirm the bought products (Story 1.2)."""
    items = get_shopping_items(products)
    if not items:
        print(NOTHING_TO_BUY)
        return

    print("=== Einkauf abschliessen ===")
    for line in build_shopping_lines(items, numbered=True):
        print(line)

    while True:
        text = input("Gekaufte Nummern (z. B. 1,3 oder alle, x = Abbrechen): ")
        if is_cancel(text):
            return
        try:
            numbers = parse_selection(text, len(items))
        except ValueError as error:
            print(error)
            continue
        break

    summary = []
    for number in sorted(numbers):
        product = items[number - 1]
        product["menge"] += product["nachkaufmenge"]
        summary.append(f"{product['name']} +{product['nachkaufmenge']}")
    print("Aufgefüllt: " + ", ".join(summary) + ".")


def export_shopping_list(products):
    """Export the shopping list to einkaufsliste.txt (Story 1.3)."""
    items = get_shopping_items(products)
    if not items:
        print(NOTHING_TO_BUY)
        return
    lines = build_shopping_lines(items)
    try:
        with open(SHOPPING_FILE, "w", encoding="utf-8") as file:
            file.write("Einkaufsliste\n\n")
            file.write("\n".join(lines) + "\n")
    except OSError:
        print(f"Fehler: {SHOPPING_FILE} kann nicht geschrieben werden.")
        return
    print(f"Einkaufsliste gespeichert in {SHOPPING_FILE}")
