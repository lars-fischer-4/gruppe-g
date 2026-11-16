"""Automatische Einkaufsliste

Konsolenanwendung zur Verwaltung des Vorrats. Fällt ein Produkt unter
seine Mindestmenge, erscheint es auf der Einkaufsliste.
"""

def show_shopping_list(products):
    """1 - Show all products below their minimum quantity."""
    print("TODO: Einkaufsliste anzeigen (nach Geschäft und Kosten)")


def show_stock(products):
    """2 - Show the stock (2.1 Terminal, 2.2 Export als Datei)."""
    print("TODO: Bestand anzeigen")


def consume_product(products):
    """3 - Reduce the quantity of a product."""
    print("TODO: Produkt verbrauchen")


def refill_or_delete_product(products):
    """4 - Increase the quantity of a product or delete it."""
    print("TODO: Produkt auffüllen / löschen")


def add_product(products):
    """5 - Add a new product."""
    print("TODO: Neues Produkt hinzufügen")


def edit_product(products):
    """6 - Edit a product (6.1 Mindestmenge, 6.2 Preis, 6.3 Bezugsort)."""
    print("TODO: Produkt bearbeiten")

MENU_ITEMS = [
    ("1", "Einkaufsliste anzeigen", show_shopping_list),
    ("2", "Bestand anzeigen", show_stock),
    ("3", "Produkt verbrauchen", consume_product),
    ("4", "Produkt auffüllen / löschen", refill_or_delete_product),
    ("5", "Neues Produkt hinzufügen", add_product),
    ("6", "Produkt bearbeiten", edit_product),
]
EXIT_CHOICE = "7"


def show_menu():
    """Print the main menu."""
    print()
    print("=== Hauptmenü ===")
    for number, text, _ in MENU_ITEMS:
        print(f"{number:>2}  {text}")
    print(f"{EXIT_CHOICE:>2}  Programm beenden")


def run_menu(products):
    """Show the main menu until the user exits the program."""
    while True:
        show_menu()
        choice = input("Auswahl: ").strip()
        if choice == EXIT_CHOICE:
            return
        for number, _, function in MENU_ITEMS:
            if choice == number:
                print()
                function(products)
                break
        else:
            print(f"Ungültige Auswahl. Bitte 1-{EXIT_CHOICE} wählen.")


def main():
    """Start the program and show the main menu."""
    print("=== Automatische Einkaufsliste ===")
    products = []  # TODO: load_stock() 
    try:
        run_menu(products)
    except (KeyboardInterrupt, EOFError):
        print()
        print("Programm abgebrochen.")
        return
    print("Auf Wiedersehen!")


if __name__ == "__main__":
    main()