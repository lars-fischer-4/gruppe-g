"""Check user input and ask again until it is valid (Story 5.3).

check_* functions check one text and raise ValueError with a reason.
ask_* functions repeat the question until the input is valid or
"x" is entered.
"""

CANCEL = "x"
MAX_QUANTITY = 9999
MAX_PRICE = 9999.99
MAX_DECIMALS = 2
MAX_TEXT_LENGTH = 40


def is_whole_number(text):
    """Return True if text only consists of the digits 0-9."""
    # isdigit() alone would also accept characters like "²" or "٣",
    # which int() cannot convert. isascii() limits it to 0-9.
    return text.isascii() and text.isdigit()


def check_int(text, label, minimum, maximum=MAX_QUANTITY):
    """Return text as a whole number between minimum and maximum.

    Raise ValueError with the reason if the text is not valid.
    """
    text = text.strip()
    negative = text.startswith("-")
    digits = text[1:] if negative else text
    # Only plain numbers like 7 or -3; int() would also accept "+7"
    # or "1_000".
    if not is_whole_number(digits):
        raise ValueError(f"{label} ist keine ganze Zahl.")
    value = -int(digits) if negative else int(digits)
    if value < minimum:
        raise ValueError(f"{label} muss mindestens {minimum} sein.")
    if value > maximum:
        raise ValueError(f"{label} darf höchstens {maximum} sein.")
    return value


def is_decimal_number(text):
    """Return True if text looks like 12, 12.5 or 12.50 (2 decimals)."""
    whole, dot, decimals = text.partition(".")
    if not is_whole_number(whole):
        return False
    if dot == "":
        return True
    return is_whole_number(decimals) and len(decimals) <= MAX_DECIMALS


def check_price(text, label="Preis"):
    """Return text as a price from 0 to MAX_PRICE with max. 2 decimals.

    Raise ValueError with the reason if the text is not valid.
    """
    text = text.strip()
    if "," in text:
        raise ValueError(
            f"{label}: Bitte einen Punkt als Dezimaltrennzeichen "
            "verwenden, z. B. 1.75."
        )
    negative = text.startswith("-")
    number = text[1:] if negative else text

    # We check the format ourselves instead of only calling float(),
    # because float() also accepts "1e2", "nan" or "inf".
    if not is_decimal_number(number):
        whole, _, decimals = number.partition(".")
        if is_whole_number(whole) and is_whole_number(decimals):
            raise ValueError(
                f"{label} darf höchstens {MAX_DECIMALS} "
                "Nachkommastellen haben."
            )
        raise ValueError(f"{label} ist keine Zahl, z. B. 1.75.")

    value = float(number)
    if negative and value != 0:
        raise ValueError(f"{label} darf nicht negativ sein.")
    if value > MAX_PRICE:
        raise ValueError(f"{label} darf höchstens {MAX_PRICE:.2f} sein.")
    return value


def check_text(text, label):
    """Return text without surrounding spaces.

    Raise ValueError if it is empty, too long or contains forbidden
    characters.
    """
    text = text.strip()
    if text == "":
        raise ValueError(f"{label} darf nicht leer sein.")
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(
            f"{label} darf höchstens {MAX_TEXT_LENGTH} Zeichen lang sein."
        )
    if ";" in text:
        raise ValueError(f"{label} darf kein Semikolon enthalten.")
    if not text.isprintable():
        raise ValueError(f"{label} enthält ungültige Zeichen.")
    return text


def is_cancel(text):
    """Return True if the user wants to cancel the current input."""
    return text.strip().lower() == CANCEL


def ask_int(prompt, label, minimum, maximum=MAX_QUANTITY):
    """Ask until a whole number in range is entered. None on cancel."""
    while True:
        text = input(prompt)
        if is_cancel(text):
            return None
        try:
            return check_int(text, label, minimum, maximum)
        except ValueError as error:
            print(error)


def ask_yes_no(prompt):
    """Ask until the answer is j/ja or n/nein. Return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("j", "ja"):
            return True
        if answer in ("n", "nein"):
            return False
        print("Bitte j oder n eingeben.")


def ask_price(prompt, label="Preis"):
    """Ask until a valid price is entered. Return None on cancel."""
    while True:
        text = input(prompt)
        if is_cancel(text):
            return None
        try:
            return check_price(text, label)
        except ValueError as error:
            print(error)


def ask_text(prompt, label):
    """Ask until a valid text is entered. Return None on cancel."""
    while True:
        text = input(prompt)
        if is_cancel(text):
            return None
        try:
            return check_text(text, label)
        except ValueError as error:
            print(error)
