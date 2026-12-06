"""Main menu: show the items and start the chosen one (Story 5.0)."""

from einkaufsliste import storage
from einkaufsliste.features import shopping_list, stock

# Each entry: (input number, menu text, function taking the products).
MENU_ITEMS = [
    ("1", "Bestand anzeigen", stock.show_stock),
    ("2", "Bestand durchsuchen", stock.search_stock),
    ("3", "Neues Produkt hinzufügen", stock.add_product),
    ("4", "Produkt verbrauchen", stock.consume_product),
    ("5", "Produkt auffüllen / löschen", stock.refill_or_delete_product),
    ("6", "Produkt bearbeiten", stock.edit_product),
    ("7", "Einkaufsliste anzeigen", shopping_list.show_shopping_list),
    ("8", "Einkauf abschliessen", shopping_list.complete_purchase),
    ("9", "Einkaufsliste exportieren", shopping_list.export_shopping_list),
    ("10", "CSV importieren", storage.import_csv),
]
EXIT_CHOICE = "0"


def show_menu():
    """Print the main menu."""
    print()
    print("=== Hauptmenü ===")
    for number, text, _ in MENU_ITEMS:
        print(f"{number:>2}  {text}")
    print(f"{EXIT_CHOICE:>2}  Beenden")


def exit_program(products):
    """Save the stock. Return True if exiting is allowed (Story 5.4)."""
    if storage.save_stock(products):
        return True
    answer = input("Trotzdem beenden? j/n: ").strip().lower()
    return answer == "j"


def run_menu(products):
    """Show the main menu until the user exits the program."""
    while True:
        show_menu()
        choice = input("Auswahl: ").strip()
        if choice == EXIT_CHOICE:
            if exit_program(products):
                return
            continue
        for number, _, function in MENU_ITEMS:
            if choice == number:
                print()
                function(products)
                break
        else:
            # The loop found no matching menu number.
            print("Ungültige Auswahl.")
