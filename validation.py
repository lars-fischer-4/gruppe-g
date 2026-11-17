"""
Eingaben validieren 

"""
 
import math
 
 
 
def check_int(text, label, minimum):
    """Return text as a whole number >= minimum or raise ValueError."""
    try:
        value = int(text.strip())
    except ValueError:
        raise ValueError(f"{label} ist keine ganze Zahl.")
    if value < minimum:
        raise ValueError(f"{label} muss mindestens {minimum} sein.")
    return value
 
 
def check_price(text, label="Preis"):
    """Return text as a price >= 0 or raise ValueError."""
    text = text.strip()
    if "," in text:
        raise ValueError(f"{label}: Bitte einen Punkt als Dezimaltrennzeichen verwenden, z. B. 1.75.")
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"{label} ist keine Zahl.")
    if not math.isfinite(value):
        raise ValueError(f"{label} ist keine Zahl.")
    if value < 0:
        raise ValueError(f"{label} darf nicht negativ sein.")
    return value
 
 
def check_text(text, label):
    """Return text without surrounding spaces or raise ValueError."""
    text = text.strip()
    if text == "":
        raise ValueError(f"{label} darf nicht leer sein.")
    if ";" in text:
        raise ValueError(f"{label} darf kein Semikolon enthalten.")
    return text
 
 
 