
"""Daten laden, speichern und importieren"""
 
import csv
 
from validation import check_int, check_price, check_text, is_cancel
 
STOCK_FILE = "bestand.csv"
 
COLUMNS = ["name", "menge", "mindestmenge", "nachkaufmenge", "preis", "bezugsort"]
 
 
def parse_row(row):
    """Turn one CSV row into a product.
    """
    if len(row) != len(COLUMNS):
        raise ValueError(f"Die Zeile hat {len(row)} statt {len(COLUMNS)} Spalten.")
    name, menge, mindestmenge, nachkaufmenge, preis, bezugsort = row
    return {
        "name": check_text(name, "Name"),
        "menge": check_int(menge, "Menge", 0),
        "mindestmenge": check_int(mindestmenge, "Mindestmenge", 1),
        "nachkaufmenge": check_int(nachkaufmenge, "Nachkaufmenge", 1),
        "preis": check_price(preis),
        "bezugsort": check_text(bezugsort, "Bezugsort"),
    }
 
 
def find_product(products, name):
    """Return the product with this name (case-insensitive) or None."""
    for product in products:
        if product["name"].lower() == name.lower():
            return product
    return None
 
 
def load_stock():
    """Load the products from STOCK_FILE.
    """
    products = []
    try:
        with open(STOCK_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, delimiter=";")
 
            header = next(reader, None)
            if header is None or [column.strip().lower() for column in header] != COLUMNS:
                print(f"Fehler: Die Spaltennamen in {STOCK_FILE} stimmen nicht.")
                print("Erwartet: " + ";".join(COLUMNS))
                return None
 
            for line_number, row in enumerate(reader, start=2):
                if not any(value.strip() for value in row):
                    continue
                try:
                    product = parse_row(row)
                except ValueError as error:
                    print(f"Zeile {line_number} übersprungen: {error}")
                    continue
                if find_product(products, product["name"]) is not None:
                    print(f"Zeile {line_number} übersprungen: {product['name']} ist doppelt.")
                    continue
                products.append(product)
 
    except FileNotFoundError:
        print(f"Hinweis: {STOCK_FILE} nicht gefunden. Start mit leerem Bestand.")
        return []
    except OSError:
        print(f"Fehler: {STOCK_FILE} kann nicht gelesen werden.")
        return None
 
    if len(products) == 1:
        print("1 Produkt geladen")
    else:
        print(f"{len(products)} Produkte geladen")
    return products
 
 
def save_stock(products):
    """Write all products to STOCK_FILE (Story 5.4). Return True on success."""
    try:
        with open(STOCK_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(COLUMNS)
            for product in products:
                writer.writerow([
                    product["name"],
                    product["menge"],
                    product["mindestmenge"],
                    product["nachkaufmenge"],
                    f"{product['preis']:.2f}",
                    product["bezugsort"],
                ])
    except OSError:
        print(f"Fehler: {STOCK_FILE} kann nicht gespeichert werden.")
        return False
    if len(products) == 1:
        print("1 Produkt gespeichert")
    else:
        print(f"{len(products)} Produkte gespeichert")
    return True


def import_csv(products):
    """Import products from a CSV file (Story 5.2)."""
    path = input("Pfad der CSV-Datei (x = Abbrechen): ").strip()
    if is_cancel(path):
        return

    imported = 0
    skipped = 0
    try:
        with open(path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, delimiter=";")
            header = next(reader, None)
            if header is None or [column.strip().lower() for column in header] != COLUMNS:
                print("Fehler: Die Spaltennamen stimmen nicht.")
                print("Erwartet: " + ";".join(COLUMNS))
                return

            for line_number, row in enumerate(reader, start=2):
                if not any(value.strip() for value in row):
                    continue
                try:
                    product = parse_row(row)
                except ValueError as error:
                    print(f"Zeile {line_number}: {error}")
                    skipped += 1
                    continue
                if find_product(products, product["name"]) is not None:
                    print(f"Zeile {line_number}: {product['name']} existiert schon.")
                    skipped += 1
                    continue
                products.append(product)
                imported += 1
    except FileNotFoundError:
        print(f"Datei {path} wurde nicht gefunden.")
        return
    except (OSError, UnicodeDecodeError):
        print(f"Fehler: {path} kann nicht gelesen werden.")
        return

    print(f"{imported} importiert, {skipped} übersprungen")
 
