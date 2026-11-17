"""
Eingaben validieren 

"""
 
import math
 
CANCEL = "x"
 
 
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
 
 
 def is_cancel(text):
     """Return True if the user wants to cancel the current input."""
     return text.strip().lower() == CANCEL
  
  
 def ask_int(prompt, label, minimum):
     """Ask until a whole number >= minimum is entered. None means cancel."""
     while True:
         text = input(prompt)
         if is_cancel(text):
             return None
         try:
             return check_int(text, label, minimum)
         except ValueError as error:
             print(error)
  
  
 def ask_price(prompt, label="Preis"):
     """Ask until a valid price is entered. None means cancel."""
     while True:
         text = input(prompt)
         if is_cancel(text):
             return None
         try:
             return check_price(text, label)
         except ValueError as error:
             print(error)
  
  
 def ask_text(prompt, label):
     """Ask until a valid text is entered. None means cancel."""
     while True:
         text = input(prompt)
         if is_cancel(text):
             return None
         try:
             return check_text(text, label)
         except ValueError as error:
             print(error)
  
