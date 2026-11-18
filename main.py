"""Automatische Einkaufsliste
 
Konsolenanwendung zur Verwaltung des Vorrats. Fällt ein Produkt unter
seine Mindestmenge, erscheint es auf der Einkaufsliste.
 
"""
 
import menu
import storage


def main():
    """Start the program and show the main menu."""
    print("=== Automatische Einkaufsliste ===")
    products = storage.load_stock()
    if products is None:
        return 
    try:
        menu.run_menu(products)
    except (KeyboardInterrupt, EOFError):
        print()
        print("Programm abgebrochen.")
        return
    print("Auf Wiedersehen!")
 
 
if __name__ == "__main__":
    main()