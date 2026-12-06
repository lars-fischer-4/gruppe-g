"""Load, save and import the stock as CSV (Stories 5.1, 5.2, 5.4)."""

import csv
from pathlib import Path

from einkaufsliste.utils.validation import (
    check_int,
    check_price,
    check_text,
    is_cancel,
)

# The data folder is next to the package folder, so the program
# finds its files no matter from which folder it is started.
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
STOCK_FILE = DATA_DIR / "bestand.csv"
DEMO_FILE = DATA_DIR / "beispiel_bestand.csv"

COLUMNS = [
    "name", "quantity", "min_quantity", "refill_quantity", "price", "store",
]


class HeaderError(Exception):
    """Raised when the CSV header has the wrong column names."""


def parse_row(row):
    """Return a CSV row as a product dictionary or raise ValueError."""
    if len(row) != len(COLUMNS):
        raise ValueError(
            f"Die Zeile hat {len(row)} statt {len(COLUMNS)} Spalten."
        )
    name, quantity, min_quantity, refill_quantity, price, store = row
    return {
        "name": check_text(name, "Name"),
        "quantity": check_int(quantity, "Menge", 0),
        "min_quantity": check_int(min_quantity, "Mindestmenge", 1),
        "refill_quantity": check_int(refill_quantity, "Nachkaufmenge", 1),
        "price": check_price(price),
        "store": check_text(store, "Bezugsort"),
    }


def find_product(products, name):
    """Return the product with this name (case-insensitive) or None."""
    for product in products:
        if product["name"].lower() == name.lower():
            return product
    return None


def read_products(path, existing):
    """Read all valid products from a CSV file.

    Invalid rows and names that already exist (in `existing` or earlier
    in the file) are skipped with a message. Return the tuple
    (new_products, skipped_count). Raise HeaderError if the column
    names are wrong; file errors are passed on to the caller.
    """
    new_products = []
    skipped = 0
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=";")
        header = next(reader, None)
        if header is None:
            return new_products, skipped  # completely empty file
        names = [column.strip().lower() for column in header]
        if names != COLUMNS:
            raise HeaderError()

        for row in reader:
            # Use reader.line_num instead of counting rows ourselves:
            # a value in quotes may contain a line break, so one row can
            # contain several lines. This way messages show the real line.
            line_number = reader.line_num
            if not any(value.strip() for value in row):
                continue  # ignore empty lines
            try:
                product = parse_row(row)
            except ValueError as error:
                print(f"Zeile {line_number} übersprungen: {error}")
                skipped += 1
                continue
            name = product["name"]
            duplicate = (find_product(existing, name)
                         or find_product(new_products, name))
            if duplicate:
                print(
                    f"Zeile {line_number} übersprungen: "
                    f"{name} existiert schon."
                )
                skipped += 1
                continue
            new_products.append(product)
    return new_products, skipped


def print_read_error(path, error):
    """Print a clear message for an error while reading path."""
    name = Path(path).name
    if isinstance(error, HeaderError):
        print(f"Fehler: Die Spaltennamen in {name} stimmen nicht.")
        print("Erwartet: " + ";".join(COLUMNS))
    elif isinstance(error, PermissionError):
        print(f"Fehler: Keine Berechtigung, um {name} zu lesen.")
    elif isinstance(error, IsADirectoryError):
        print(f"Fehler: {name} ist ein Ordner und keine Datei.")
    elif isinstance(error, UnicodeDecodeError):
        print(f"Fehler: {name} ist nicht im Format UTF-8 gespeichert.")
    elif isinstance(error, csv.Error):
        print(f"Fehler: {name} ist keine gültige CSV-Datei ({error}).")
    else:
        print(f"Fehler: {name} kann nicht gelesen werden ({error}).")


def print_count(count, action):
    """Print a message like '5 Produkte geladen' (correct plural)."""
    if count == 1:
        print(f"1 Produkt {action}")
    else:
        print(f"{count} Produkte {action}")


def load_stock():
    """Load the products from STOCK_FILE (Story 5.1).

    Return the list of products, an empty list if the file does not
    exist, or None if the file exists but cannot be used (the program
    then stops).
    """
    try:
        products, _ = read_products(STOCK_FILE, [])
    except FileNotFoundError:
        print(
            f"Hinweis: {STOCK_FILE.name} nicht gefunden. "
            "Start mit leerem Bestand."
        )
        demo = DEMO_FILE.relative_to(PROJECT_DIR).as_posix()
        print("Tipp: Beispieldaten als Haushaltsverwalter/in "
              f"importieren: {demo}")
        return []
    except (HeaderError, OSError, UnicodeDecodeError, csv.Error) as error:
        print_read_error(STOCK_FILE, error)
        return None
    print_count(len(products), "geladen")
    return products


def save_stock(products):
    """Write all products to STOCK_FILE (Story 5.4). Return success."""
    try:
        DATA_DIR.mkdir(exist_ok=True)
        with open(STOCK_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(COLUMNS)
            for product in products:
                writer.writerow([
                    product["name"],
                    product["quantity"],
                    product["min_quantity"],
                    product["refill_quantity"],
                    f"{product['price']:.2f}",
                    product["store"],
                ])
    except PermissionError:
        print(
            f"Fehler: Keine Berechtigung, um {STOCK_FILE.name} "
            "zu speichern."
        )
        print(
            "Ist die Datei schreibgeschützt oder in einem anderen "
            "Programm geöffnet?"
        )
        return False
    except OSError as error:
        print(
            f"Fehler: {STOCK_FILE.name} kann nicht gespeichert "
            f"werden ({error})."
        )
        return False
    print_count(len(products), "gespeichert")
    return True


def resolve_path(text):
    """Return the file path for the user input text.

    A relative path is first searched from the current folder, then
    from the project folder, so "data/beispiel_bestand.csv" works
    from everywhere.
    """
    path = Path(text)
    if not path.is_absolute() and not path.exists():
        return PROJECT_DIR / path
    return path


def import_csv(products):
    """Import products from a CSV file into the stock (Story 5.2)."""
    while True:
        path = input("Pfad der CSV-Datei (x = Abbrechen): ").strip().strip('"')
        if is_cancel(path):
            return
        if path != "":
            break
        print("Der Pfad darf nicht leer sein.")

    try:
        new_products, skipped = read_products(resolve_path(path), products)
    except FileNotFoundError:
        print(f"Datei {path} wurde nicht gefunden.")
        return
    except (HeaderError, OSError, UnicodeDecodeError, csv.Error) as error:
        # Nothing is imported if the file cannot be read completely.
        print_read_error(path, error)
        return

    if not new_products and skipped == 0:
        # Empty file or only the header line.
        print("Die Datei enthält keine Produkte.")
        return
    products.extend(new_products)
    print(f"{len(new_products)} importiert, {skipped} übersprungen")
