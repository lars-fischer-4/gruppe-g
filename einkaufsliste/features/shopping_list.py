"""Show, complete and export the shopping list (Stories 1.1-1.3)."""

from einkaufsliste.storage import DATA_DIR
from einkaufsliste.utils.validation import (
    MAX_QUANTITY,
    is_cancel,
    is_whole_number,
)

SHOPPING_FILE = DATA_DIR / "einkaufsliste.txt"
NOTHING_TO_BUY = "Nichts nachzukaufen."


def get_shopping_items(products):
    """Return the products to buy, sorted by store and name (Story 1.1).

    A product is on the list if quantity is below min_quantity.
    """
    items = [p for p in products if p["quantity"] < p["min_quantity"]]
    # Sort by store first, so products of one store are together.
    items.sort(key=lambda p: (p["store"].lower(), p["name"].lower()))
    return items


def item_cost(product):
    """Return the cost of buying the refill quantity of a product."""
    return round(product["refill_quantity"] * product["price"], 2)


def build_shopping_lines(items, numbered=False):
    """Return the shopping list as text lines, grouped by store.

    Items must be sorted like get_shopping_items() returns them.
    With numbered=True every product gets a number (used in Story 1.2).
    """
    lines = []
    number = 0
    total = 0.0
    subtotal = 0.0
    current_store = None  # store of the group we are currently writing

    for product in items:
        # Case does not matter: "coop" and "Coop" are one group.
        store_key = product["store"].lower()
        if store_key != current_store:
            # New store: close the previous group with its subtotal.
            if current_store is not None:
                lines.append(f"  Zwischensumme: CHF {subtotal:.2f}")
                lines.append("")
            current_store = store_key
            subtotal = 0.0
            store = product["store"]
            lines.append(store[0].upper() + store[1:])

        number += 1
        cost = item_cost(product)
        subtotal += cost
        total += cost
        prefix = f"{number:>2}. " if numbered else "  "
        lines.append(
            f"{prefix}{product['name']}: {product['refill_quantity']} × "
            f"CHF {product['price']:.2f} = CHF {cost:.2f}"
        )

    # Close the last group and add the total.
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
    """Return the chosen list numbers (1 to count) or raise ValueError.

    Accepts "alle" or numbers separated by commas, e.g. "1,3".
    A number entered twice is only counted once.
    """
    text = text.strip().lower()
    if text == "":
        raise ValueError("Die Eingabe darf nicht leer sein.")
    if text == "alle":
        return list(range(1, count + 1))

    numbers = []
    for part in text.split(","):
        part = part.strip()
        if part == "":
            raise ValueError("Zwischen zwei Kommas fehlt eine Nummer.")
        if not is_whole_number(part):
            raise ValueError(f"«{part}» ist keine gültige Nummer.")
        number = int(part)
        if number < 1 or number > count:
            raise ValueError(
                f"Nummer {number} ist nicht in der Liste (1 bis {count})."
            )
        if number not in numbers:
            numbers.append(number)
    return numbers


def find_too_full(items, numbers):
    """Return messages for chosen items that would exceed MAX_QUANTITY."""
    messages = []
    for number in sorted(numbers):
        product = items[number - 1]
        new_quantity = product["quantity"] + product["refill_quantity"]
        if new_quantity > MAX_QUANTITY:
            messages.append(
                f"{product['name']}: Die Menge würde {new_quantity} "
                f"betragen (Maximum {MAX_QUANTITY})."
            )
    return messages


def complete_purchase(products):
    """Refill the bought products in one step (Story 1.2)."""
    items = get_shopping_items(products)
    if not items:
        print(NOTHING_TO_BUY)
        return

    print("=== Einkauf abschliessen ===")
    for line in build_shopping_lines(items, numbered=True):
        print(line)

    # Ask until the whole selection is valid. Only then the stock is
    # changed, so an invalid input never changes anything.
    while True:
        text = input("Gekaufte Nummern (z. B. 1,3 oder alle, x = Abbrechen): ")
        if is_cancel(text):
            return
        try:
            numbers = parse_selection(text, len(items))
        except ValueError as error:
            print(error)
            continue
        # Check everything before the first change, so nothing is
        # changed if only one of the chosen products does not fit.
        problems = find_too_full(items, numbers)
        if problems:
            for message in problems:
                print(message)
            print("Es wurde nichts geändert. Bitte neu auswählen.")
            continue
        break

    summary = []
    for number in sorted(numbers):
        # List numbers start at 1, indexes at 0.
        product = items[number - 1]
        product["quantity"] += product["refill_quantity"]
        summary.append(f"{product['name']} +{product['refill_quantity']}")
    print("Aufgefüllt: " + ", ".join(summary) + ".")


def export_shopping_list(products):
    """Export the shopping list to SHOPPING_FILE (Story 1.3)."""
    items = get_shopping_items(products)
    if not items:
        print(NOTHING_TO_BUY)
        return
    lines = build_shopping_lines(items)
    try:
        with open(SHOPPING_FILE, "w", encoding="utf-8") as file:
            file.write("Einkaufsliste\n\n")
            file.write("\n".join(lines) + "\n")
    except PermissionError:
        print(
            f"Fehler: Keine Berechtigung, um {SHOPPING_FILE.name} "
            "zu schreiben."
        )
        print(
            "Ist die Datei schreibgeschützt oder in einem anderen "
            "Programm geöffnet?"
        )
        return
    except OSError as error:
        print(
            f"Fehler: {SHOPPING_FILE.name} kann nicht geschrieben "
            f"werden ({error})."
        )
        return
    print(f"Einkaufsliste gespeichert in data/{SHOPPING_FILE.name}")
