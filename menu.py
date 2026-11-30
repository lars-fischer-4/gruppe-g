"""Hauptmenü: Menüpunkte anzeigen und Funktionen starten (Story 5.0)."""

import shoppingList
import stock
import storage

MENU_ITEMS = [
    ("1", "Bestand anzeigen", stock.show_stock),
    ("2", "Bestand durchsuchen", stock.search_stock),
    ("3", "Neues Produkt hinzufügen", stock.add_product),
    ("4", "Produkt verbrauchen", stock.consume_product),
    ("5", "Produkt auffüllen / löschen", stock.refill_or_delete_product),
    ("6", "Produkt bearbeiten", stock.edit_product),
    ("7", "Einkaufsliste anzeigen", shoppingList.show_shopping_list),
    ("8", "Einkauf abschliessen", shoppingList.complete_purchase),
    ("9", "Einkaufsliste exportieren", shoppingList.export_shopping_list),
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
    """Save the stock. Return True if the program may exit (Story 5.4)."""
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
            print("Ungültige Auswahl.")