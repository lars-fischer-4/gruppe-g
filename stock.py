"""
Bestand anzeigen und verwalten
"""

from storage import find_product
from validation import ask_int, ask_price, ask_text, is_cancel

EMPTY_STOCK = "Der Bestand ist leer."


def sorted_products(products):
    """Return the products sorted by name (this order is used for numbering)."""
    return sorted(products, key=lambda p: p["name"].lower())


def print_table(products):
    """Print products as a numbered table, sorted by name (Story 2.1)."""
    rows = sorted_products(products)
    name_width = max([len("Name")] + [len(p["name"]) for p in rows])
    store_width = max([len("Bezugsort")] + [len(p["bezugsort"]) for p in rows])

    print(
        f"{'Nr':>3}  {'Name':<{name_width}}  {'Menge':>5}  {'Mindestmenge':>12}  "
        f"{'Nachkaufmenge':>13}  {'Preis':>7}  {'Bezugsort':<{store_width}}"
    )
    for number, p in enumerate(rows, start=1):
        print(
            f"{number:>3}  {p['name']:<{name_width}}  {p['menge']:>5}  {p['mindestmenge']:>12}  "
            f"{p['nachkaufmenge']:>13}  {p['preis']:>7.2f}  {p['bezugsort']:<{store_width}}"
        )
    count = len(rows)
    print(f"{count} Produkt" if count == 1 else f"{count} Produkte")


def show_stock(products):
    """Show the stock as a table (Story 2.1)."""
    if not products:
        print(EMPTY_STOCK)
        return
    print_table(products)


def search_stock(products):
    """Search the stock by name or store (Story 2.2)."""
    if not products:
        print(EMPTY_STOCK)
        return

    while True:
        print("Suchen nach: 1 Name, 2 Bezugsort (x = Abbrechen)")
        mode = input("Auswahl: ").strip()
        if is_cancel(mode):
            return
        if mode in ("1", "2"):
            break
        print("Ungültige Auswahl.")

    while True:
        term = input("Suchbegriff: ").strip().lower()
        if is_cancel(term):
            return
        if term != "":
            break
        print("Die Eingabe darf nicht leer sein.")

    if mode == "1":
        hits = [p for p in products if term in p["name"].lower()]
    else:
        hits = [p for p in products if p["bezugsort"].lower() == term]

    if not hits:
        print("Keine Produkte gefunden.")
        return
    print_table(hits)


def select_product(products):
    """Show the stock and ask for a product number.

    Returns the chosen product or None if the user cancels or the stock is empty.
    """
    if not products:
        print(EMPTY_STOCK)
        return None
    print_table(products)
    rows = sorted_products(products)
    while True:
        number = ask_int("Produktnummer (x = Abbrechen): ", "Produktnummer", 1)
        if number is None:
            return None
        if number > len(rows):
            print(f"Es gibt kein Produkt mit der Nummer {number}.")
            continue
        return rows[number - 1]


def add_product(products):
    """Add a new product (Story 3.3)."""
    print("TODO: Neues Produkt hinzufügen")


def consume_product(products):
    """Reduce the quantity of a product (Story 3.1)."""
    print("TODO: Produkt verbrauchen")


def refill_or_delete_product(products):
    """Refill or delete a product (Story 3.2)."""
    print("TODO: Produkt auffüllen / löschen")


def edit_product(products):
    """Edit a product (Stories 4.1 - 4.3)."""
    print("TODO: Produkt bearbeiten")