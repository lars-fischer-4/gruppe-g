"""Main menu: show the items of the chosen role (Story 5.0)."""

from einkaufsliste import roles, storage
from einkaufsliste.features import shopping_list, stock
from einkaufsliste.roles import MANAGER, MEMBER, SHOPPER
from einkaufsliste.utils.validation import ask_yes_no

EVERYONE = (MEMBER, SHOPPER, MANAGER)

# Each entry: (menu text, function taking the products, allowed roles).
# The numbers are not stored: every role gets 1, 2, 3, ... in the order
# of this list, so a role never sees gaps in the numbering.
MENU_ITEMS = [
    ("Bestand anzeigen", stock.show_stock, EVERYONE),
    ("Bestand durchsuchen", stock.search_stock, EVERYONE),
    ("Neues Produkt hinzufügen", stock.add_product, (MANAGER,)),
    ("Produkt verbrauchen", stock.consume_product, (MEMBER,)),
    ("Produkt auffüllen / löschen", stock.refill_or_delete_product,
     (MANAGER,)),
    ("Produkt bearbeiten", stock.edit_product, (MANAGER,)),
    ("Einkaufsliste anzeigen", shopping_list.show_shopping_list,
     (SHOPPER, MANAGER)),
    ("Einkauf abschliessen", shopping_list.complete_purchase, (SHOPPER,)),
    ("Einkaufsliste exportieren", shopping_list.export_shopping_list,
     (SHOPPER,)),
    ("CSV importieren", storage.import_csv, (MANAGER,)),
]
EXIT_CHOICE = "0"
SWITCH_CHOICE = "r"


def items_for_role(role):
    """Return the menu items (text, function) the role may use."""
    return [(text, function) for text, function, allowed in MENU_ITEMS
            if role in allowed]


def show_menu(role):
    """Print the main menu of a role."""
    print()
    print(f"=== Hauptmenü ({roles.role_name(role)}) ===")
    for number, (text, _) in enumerate(items_for_role(role), start=1):
        print(f"{number:>2}  {text}")
    print(f"{SWITCH_CHOICE:>2}  Rolle wechseln")
    print(f"{EXIT_CHOICE:>2}  Beenden")


def exit_program(products):
    """Save the stock. Return True if exiting is allowed (Story 5.4).

    If saving fails, the user decides whether to exit anyway.
    """
    if storage.save_stock(products):
        return True
    return ask_yes_no("Trotzdem beenden? j/n: ")


def run_role_menu(role, products):
    """Run the menu of one role.

    Return True if the program should end, or False if the user
    wants to change the role.
    """
    items = items_for_role(role)
    while True:
        show_menu(role)
        choice = input("Auswahl: ").strip().lower()
        if choice == EXIT_CHOICE:
            if exit_program(products):
                return True
            continue
        if choice == SWITCH_CHOICE:
            return False
        if choice.isascii() and choice.isdigit():
            number = int(choice)
            if 1 <= number <= len(items):
                print()
                items[number - 1][1](products)
                continue
        print("Ungültige Auswahl.")


def run_menu(products):
    """Ask for the role and run its menu until the user exits."""
    while True:
        role = roles.ask_role()
        if role is None:
            if exit_program(products):
                return
            continue
        if run_role_menu(role, products):
            return
