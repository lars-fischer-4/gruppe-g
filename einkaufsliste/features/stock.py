"""Show, search and manage the stock (Stories 2.x, 3.x, 4.x)."""

from einkaufsliste.storage import find_product
from einkaufsliste.utils.validation import (
    MAX_QUANTITY,
    ask_int,
    ask_price,
    ask_text,
    ask_yes_no,
    is_cancel,
)

EMPTY_STOCK = "Der Bestand ist leer."


def sorted_products(products):
    """Return the products sorted by name (used for the numbering)."""
    return sorted(products, key=lambda p: p["name"].lower())


def print_table(products):
    """Print a numbered table sorted by name (Story 2.1)."""
    rows = sorted_products(products)
    # Each text column is as wide as its longest value (or its title).
    name_width = max([len("Name")] + [len(p["name"]) for p in rows])
    store_width = max([len("Bezugsort")] + [len(p["store"]) for p in rows])

    print(
        f"{'Nr':>3}  {'Name':<{name_width}}  {'Menge':>5}  "
        f"{'Mindestmenge':>12}  "
        f"{'Nachkaufmenge':>13}  {'Preis':>7}  {'Bezugsort':<{store_width}}"
    )
    for number, p in enumerate(rows, start=1):
        print(
            f"{number:>3}  {p['name']:<{name_width}}  {p['quantity']:>5}  "
            f"{p['min_quantity']:>12}  {p['refill_quantity']:>13}  "
            f"{p['price']:>7.2f}  {p['store']:<{store_width}}"
        )
    count = len(rows)
    print(f"{count} Produkt" if count == 1 else f"{count} Produkte")


def show_stock(products):
    """Show the stock as a table (Story 2.1)."""
    if not products:
        print(EMPTY_STOCK)
        return
    print_table(products)


def ask_choice(prompt, choices):
    """Ask until a valid choice is entered. Return None on cancel."""
    while True:
        print(prompt)
        choice = input("Auswahl: ").strip()
        if is_cancel(choice):
            return None
        if choice in choices:
            return choice
        print("Ungültige Auswahl.")


def search_stock(products):
    """Search the stock by name or filter it by store (Story 2.2)."""
    if not products:
        print(EMPTY_STOCK)
        return

    mode = ask_choice(
        "Suchen nach: 1 Name, 2 Bezugsort (x = Abbrechen)", ("1", "2")
    )
    if mode is None:
        return

    while True:
        term = input("Suchbegriff: ").strip().lower()
        if is_cancel(term):
            return
        if term != "":
            break
        print("Die Eingabe darf nicht leer sein.")

    if mode == "1":
        # Search for a part of the name, not only the exact name.
        hits = [p for p in products if term in p["name"].lower()]
    else:
        hits = [p for p in products if p["store"].lower() == term]

    if not hits:
        print("Keine Produkte gefunden.")
        return
    print_table(hits)


def select_product(products):
    """Show the stock and ask for a product number.

    Return the chosen product, or None if the user cancels or the
    stock is empty.
    """
    if not products:
        print(EMPTY_STOCK)
        return None
    print_table(products)
    # Same order as in the table, so the number matches the shown row.
    rows = sorted_products(products)
    number = ask_int(
        "Produktnummer (x = Abbrechen): ", "Produktnummer", 1, len(rows)
    )
    if number is None:
        return None
    return rows[number - 1]  # table numbers start at 1, indexes at 0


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

    quantity = ask_int("Menge: ", "Menge", 0)
    if quantity is None:
        return
    min_quantity = ask_int("Mindestmenge: ", "Mindestmenge", 1)
    if min_quantity is None:
        return
    refill_quantity = ask_int("Nachkaufmenge: ", "Nachkaufmenge", 1)
    if refill_quantity is None:
        return
    price = ask_price("Preis in CHF (z. B. 1.75): ")
    if price is None:
        return
    store = ask_text("Bezugsort: ", "Bezugsort")
    if store is None:
        return

    products.append({
        "name": name,
        "quantity": quantity,
        "min_quantity": min_quantity,
        "refill_quantity": refill_quantity,
        "price": price,
        "store": store,
    })
    print(f"{name} wurde hinzugefügt.")
    if quantity < min_quantity:
        print(f"{name} steht auf der Einkaufsliste.")


def consume_product(products):
    """Reduce the quantity of a product (Story 3.1)."""
    product = select_product(products)
    if product is None:
        return
    if product["quantity"] == 0:
        print(f"Von {product['name']} ist nichts mehr vorhanden.")
        return

    # Maximum is the current quantity, so the stock cannot go negative.
    amount = ask_int(
        "Verbrauchte Menge (x = Abbrechen): ",
        "Verbrauchte Menge",
        1,
        product["quantity"],
    )
    if amount is None:
        return

    product["quantity"] -= amount
    print(f"{product['name']}: neue Menge {product['quantity']}.")
    if product["quantity"] < product["min_quantity"]:
        print(f"{product['name']} steht jetzt auf der Einkaufsliste.")


def refill_or_delete_product(products):
    """Refill or delete a product (Story 3.2)."""
    product = select_product(products)
    if product is None:
        return

    action = ask_choice("1 Auffüllen, 2 Löschen (x = Abbrechen)", ("1", "2"))
    if action is None:
        return

    if action == "1":
        # The total stock may not exceed MAX_QUANTITY either, otherwise
        # the saved file would contain a quantity that cannot be loaded.
        free_space = MAX_QUANTITY - product["quantity"]
        if free_space < 1:
            print(f"Von {product['name']} sind schon {MAX_QUANTITY} "
                  "vorhanden (Maximum).")
            return
        amount = ask_int(
            f"Aufgefüllte Menge (höchstens {free_space}, "
            "x = Abbrechen): ",
            "Aufgefüllte Menge",
            1,
            free_space,
        )
        if amount is None:
            return
        product["quantity"] += amount
        print(f"{product['name']}: neue Menge {product['quantity']}.")
    else:
        question = f"{product['name']} wirklich löschen? j/n: "
        if ask_yes_no(question):
            products.remove(product)
            print(f"{product['name']} wurde gelöscht.")
        else:
            print("Nicht gelöscht.")


def edit_product(products):
    """Edit min/refill quantity, price or store (Stories 4.1-4.3)."""
    product = select_product(products)
    if product is None:
        return

    choice = ask_choice(
        "Eigenschaft: 1 Mindestmenge, 2 Nachkaufmenge, 3 Preis, "
        "4 Bezugsort (x = Abbrechen)",
        ("1", "2", "3", "4"),
    )
    if choice is None:
        return

    if choice == "1":
        value = ask_int("Neue Mindestmenge: ", "Mindestmenge", 1)
        key = "min_quantity"
    elif choice == "2":
        value = ask_int("Neue Nachkaufmenge: ", "Nachkaufmenge", 1)
        key = "refill_quantity"
    elif choice == "3":
        value = ask_price("Neuer Preis in CHF (z. B. 0.60): ")
        key = "price"
    else:
        value = ask_text("Neuer Bezugsort: ", "Bezugsort")
        key = "store"

    # None means the user entered "x": keep the old value.
    if value is None:
        return
    product[key] = value
    print(f"{product['name']} wurde geändert.")
