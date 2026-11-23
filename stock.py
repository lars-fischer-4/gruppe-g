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
        # Teilstring suchen, nicht nur exakte Übereinstimmung.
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
    print("Neues Produkt (x = Abbrechen)")
    while True:
        name = ask_text("Name: ", "Name")
        if name is None:
            return
        if find_product(products, name) is not None:
            print(f"{name} existiert schon im Bestand.")
            continue
        break

    menge = ask_int("Menge: ", "Menge", 0)
    if menge is None:
        return
    mindestmenge = ask_int("Mindestmenge: ", "Mindestmenge", 1)
    if mindestmenge is None:
        return
    nachkaufmenge = ask_int("Nachkaufmenge: ", "Nachkaufmenge", 1)
    if nachkaufmenge is None:
        return
    preis = ask_price("Preis in CHF (z. B. 1.75): ")
    if preis is None:
        return
    bezugsort = ask_text("Bezugsort: ", "Bezugsort")
    if bezugsort is None:
        return

    products.append({
        "name": name,
        "menge": menge,
        "mindestmenge": mindestmenge,
        "nachkaufmenge": nachkaufmenge,
        "preis": preis,
        "bezugsort": bezugsort,
    })
    print(f"{name} wurde hinzugefügt.")
    if menge < mindestmenge:
        print(f"{name} steht auf der Einkaufsliste.")


def consume_product(products):
    """Reduce the quantity of a product (Story 3.1)."""
    product = select_product(products)
    if product is None:
        return

    while True:
        amount = ask_int("Verbrauchte Menge (x = Abbrechen): ", "Menge", 1)
        if amount is None:
            return
        if amount > product["menge"]:
            print(f"Es sind nur {product['menge']} {product['name']} vorhanden.")
            continue
        break

    product["menge"] -= amount
    print(f"{product['name']}: neue Menge {product['menge']}.")
    if product["menge"] < product["mindestmenge"]:
        print(f"{product['name']} steht jetzt auf der Einkaufsliste.")


def refill_or_delete_product(products):
    """Refill or delete a product (Story 3.2)."""
    product = select_product(products)
    if product is None:
        return

    while True:
        print("1 Auffüllen, 2 Löschen (x = Abbrechen)")
        action = input("Auswahl: ").strip()
        if is_cancel(action):
            return
        if action in ("1", "2"):
            break
        print("Ungültige Auswahl.")

    if action == "1":
        amount = ask_int("Aufgefüllte Menge (x = Abbrechen): ", "Menge", 1)
        if amount is None:
            return
        product["menge"] += amount
        print(f"{product['name']}: neue Menge {product['menge']}.")
    else:
        answer = input(f"{product['name']} wirklich löschen? j/n: ").strip().lower()
        if answer == "j":
            products.remove(product)
            print(f"{product['name']} wurde gelöscht.")
        else:
            print("Nicht gelöscht.")


def edit_product(products):
    """Edit a product (Stories 4.1 - 4.3)."""
    product = select_product(products)
    if product is None:
        return

    while True:
        print("Eigenschaft: 1 Mindestmenge, 2 Nachkaufmenge, 3 Preis, 4 Bezugsort (x = Abbrechen)")
        choice = input("Auswahl: ").strip()
        if is_cancel(choice):
            return
        if choice in ("1", "2", "3", "4"):
            break
        print("Ungültige Auswahl.")

    if choice == "1":
        value = ask_int("Neue Mindestmenge: ", "Mindestmenge", 1)
        key = "mindestmenge"
    elif choice == "2":
        value = ask_int("Neue Nachkaufmenge: ", "Nachkaufmenge", 1)
        key = "nachkaufmenge"
    elif choice == "3":
        value = ask_price("Neuer Preis in CHF (z. B. 0.60): ")
        key = "preis"
    else:
        value = ask_text("Neuer Bezugsort: ", "Bezugsort")
        key = "bezugsort"

    if value is None:
        return
    product[key] = value
    print(f"{product['name']} wurde geändert.")