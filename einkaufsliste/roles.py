"""Roles: the user chooses a role at the start (see README, Rollen)."""

from einkaufsliste.utils.validation import is_cancel

MEMBER = "member"
SHOPPER = "shopper"
MANAGER = "manager"

# Each entry: (input number, role key, German name shown to the user).
ROLES = [
    ("1", MEMBER, "Haushaltsmitglied"),
    ("2", SHOPPER, "Einkäufer/in"),
    ("3", MANAGER, "Haushaltsverwalter/in"),
]
EXIT_CHOICE = "0"


def role_name(role):
    """Return the German name of a role key."""
    for _, key, name in ROLES:
        if key == role:
            return name
    raise ValueError(f"Unbekannte Rolle: {role}")


def ask_role():
    """Ask for the role until it is valid.

    Return the role key, or None if the user wants to exit.
    """
    while True:
        print()
        print("=== Rolle wählen ===")
        for number, _, name in ROLES:
            print(f"{number:>2}  {name}")
        print(f"{EXIT_CHOICE:>2}  Beenden")
        choice = input("Auswahl: ").strip()
        if choice == EXIT_CHOICE or is_cancel(choice):
            return None
        for number, key, _ in ROLES:
            if choice == number:
                return key
        print("Ungültige Auswahl.")
