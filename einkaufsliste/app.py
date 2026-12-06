"""Program flow: load the stock, run the main menu, save at the end."""

from einkaufsliste import menu, storage


def run():
    """Start the program (Stories 5.1, 5.0 and 5.4)."""
    print("=== Automatische Einkaufsliste ===")
    products = storage.load_stock()
    if products is None:
        # The file exists but cannot be used. Stop without touching it.
        return
    try:
        menu.run_menu(products)
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or end of input: save anyway, so no change is lost.
        print()
        print("Programm abgebrochen. Bestand wird gespeichert.")
        if not storage.save_stock(products):
            print("Achtung: Die letzten Änderungen wurden NICHT "
                  "gespeichert.")
        return
    print("Auf Wiedersehen!")
