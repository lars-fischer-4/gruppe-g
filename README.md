# 🛒 Automatische Einkaufsliste (Console)

Kommandozeilen-App in Python für das Modul Grundlagen Programmieren (FHNW, HS26). Die App verwaltet den Vorrat eines Haushalts und erstellt daraus automatisch eine Einkaufsliste mit Kosten pro Laden.

## 📝 Analyse

**Problem**

In einem Haushalt merkt oft niemand rechtzeitig, dass ein Produkt zur Neige geht. Beim Einkaufen fehlt dann der Überblick: Man vergisst Dinge, kauft andere doppelt und weiss nicht, was der Einkauf in welchem Laden ungefähr kosten wird. Weil mehrere Personen Vorräte verbrauchen, ist nie ganz klar, was wirklich noch zu Hause ist.

**Szenario**

Ein Haushaltsmitglied nimmt am Morgen die letzten zwei Packungen Milch aus dem Kühlschrank und trägt den Verbrauch in der App ein. Die Menge fällt unter die Mindestmenge, deshalb steht Milch sofort auf der Einkaufsliste. Vor dem Einkauf öffnet die Einkäuferin die Einkaufsliste: Sie sieht, was sie bei Coop und Migros kaufen muss und was das kostet, und exportiert die Liste in eine Textdatei für unterwegs. Nach dem Einkauf bestätigt sie die gekauften Produkte; der Bestand wird in einem Schritt aufgefüllt. Beim Beenden speichert die App alles in `bestand.csv`, sodass beim nächsten Start der aktuelle Stand wieder geladen wird.

### 👤 Rollen

Die Stories unterscheiden drei Rollen. Eine Person kann mehrere Rollen haben. Im Programm wählt man die Rolle nach dem Start (siehe «Rollen im Programm» unten).

| Rolle | Beschreibung |
|-------|--------------|
| **Haushaltsmitglied** (household member) | Lebt im Haushalt, verbraucht Produkte, trägt den Verbrauch ein und schaut nach, was noch da ist. |
| **Einkäufer/in** (shopper) | Erledigt den Einkauf, braucht die Einkaufsliste mit den Kosten pro Laden und bestätigt nach dem Einkauf, was gekauft wurde. |
| **Haushaltsverwalter/in** (household manager) | Pflegt die Produktdaten (neue Produkte, Mindest- und Nachkaufmengen, Preise, Bezugsorte) und importiert Daten aus Dateien. |

### 📖 User Stories

Alle Preise sind in Schweizer Franken (CHF) und gelten pro Stück. Die Beispiele in den Akzeptanzkriterien verwenden diese Produkte aus den Beispieldaten `data/beispiel_bestand.csv`:

| Name | Menge | Mindestmenge | Nachkaufmenge | Preis | Bezugsort |
|------|------:|-------------:|--------------:|------:|-----------|
| Milch | 2 | 3 | 6 | 1.75 | Migros |
| Brot | 1 | 2 | 2 | 3.20 | Coop |
| Eier | 2 | 4 | 8 | 0.55 | Coop |
| Reis | 5 | 2 | 2 | 2.40 | Migros |
| Kaffee | 1 | 1 | 1 | 6.90 | Migros |

#### Bewusste Änderungen gegenüber den ursprünglichen User Stories

Aufgrund der Anmerkungen im Coaching haben wir einige Anforderungen der ursprünglichen User Stories bewusst abgeändert. Die Akzeptanzkriterien unten beschreiben den **aktuellen** Stand. Die Abweichungen sind hier festgehalten, damit sie nachvollziehbar sind:

| Story | Ursprüngliche Anforderung | Aktueller Stand | Grund |
|-------|---------------------------|-----------------|-------|
| 5.2 CSV importieren | Spalten `name;menge;mindestmenge;nachkaufmenge;preis;bezugsort` | Spalten `name;quantity;min_quantity;refill_quantity;price;store`. Eine Datei mit den deutschen Spaltennamen wird mit einer Fehlermeldung abgelehnt. | Einheitliche Sprachregel: Alles im Code ist englisch, nur was die Benutzerin oder der Benutzer sieht, ist deutsch (siehe «Code-Standards»). Das gilt auch für CSV-Spalten. |
| 5.0 Hauptmenü | Ein Hauptmenü mit den festen Punkten 1 bis 10 und 0 zum Beenden | Nach dem Start wählt man eine Rolle (Haushaltsmitglied, Einkäufer/in, Haushaltsverwalter/in). Jede Rolle sieht nur ihre Menüpunkte, die Nummern sind pro Rolle fortlaufend. Dazu kommen `r` (Rolle wechseln) und `0` (Beenden). Alle Funktionen der Stories sind weiterhin erreichbar. | Das Menü soll zu den Rollen der Analyse passen: Jede Person sieht nur, was zu ihren User Stories gehört (siehe «Rollen im Programm»). |
| 3.2 Auffüllen / löschen | Bei jeder anderen Antwort als `j` bleibt das Produkt erhalten | Nur `j`/`ja` und `n`/`nein` werden akzeptiert, sonst wird erneut gefragt. | Genaueres Prüfen der Eingaben (Story 5.3): Ein Tippfehler soll nicht wie eine bewusste Ablehnung behandelt werden. |

#### 1 Einkaufsliste

##### 1.1 Einkaufsliste anzeigen

**Zuständig:** Simon

> As a shopper, I want to view the automatically generated shopping list, so that I know which products I need to buy.

**Akzeptanzkriterien**

- Ein Produkt steht auf der Einkaufsliste, wenn seine Menge kleiner als die Mindestmenge ist. Milch mit Menge 2 und Mindestmenge 3 steht darauf, Kaffee mit Menge 1 und Mindestmenge 1 nicht.
- Jedes Produkt hat eine eigene Nachkaufmenge. Sie gibt an, wie viel eingekauft wird, z. B. 8 bei Eiern.
- Jeder Eintrag zeigt Name, Nachkaufmenge, Preis und Kosten, z. B. Eier: 8 × CHF 0.55 = CHF 4.40.
- Die Einträge sind nach Bezugsort gruppiert. Pro Bezugsort steht eine Zwischensumme, am Ende stehen die Gesamtkosten.
- Gross- und Kleinschreibung beim Bezugsort spielt keine Rolle. «coop» und «Coop» bilden dieselbe Gruppe.
- Coop mit Brot für CHF 6.40 und Eiern für CHF 4.40 hat die Zwischensumme CHF 10.80. Kommt Milch für CHF 10.50 bei Migros dazu, betragen die Gesamtkosten CHF 21.30.
- Ist nichts nachzukaufen, erscheint der Hinweis «Nichts nachzukaufen.» statt einer leeren Liste.

##### 1.2 Einkauf abschliessen

**Zuständig:** Simon

> As a shopper, I want to confirm which items from my current shopping list I have bought, so that my stock is refilled in one step and only the items I could not get remain on the list.

**Akzeptanzkriterien**

- Die Einkaufsliste wird nummeriert angezeigt. Ich gebe die Nummern der gekauften Produkte ein, z. B. 1,3, oder alle.
- Bei jedem gekauften Produkt wird die Nachkaufmenge zur Menge addiert. Eier mit Menge 2 und Nachkaufmenge 8 haben danach die Menge 10.
- Nicht gekaufte Produkte bleiben unverändert und stehen weiterhin auf der Einkaufsliste.
- Danach erscheint eine Zusammenfassung, z. B. «Aufgefüllt: Eier +8, Milch +6.»
- Eine ungültige Eingabe wie 0, 9 oder abc wird mit einer Meldung abgelehnt und es wird erneut gefragt. Bis dahin wird nichts geändert.
- Ist nichts nachzukaufen, erscheint «Nichts nachzukaufen.» und es wird nichts abgefragt.

##### 1.3 Einkaufsliste exportieren

**Zuständig:** Lars

> As a shopper, I want to export the shopping list as a file, so that I can take it with me when I go shopping.

**Akzeptanzkriterien**

- Die Einkaufsliste wird in die Datei «data/einkaufsliste.txt» geschrieben.
- Die Datei enthält dieselben Angaben wie die Anzeige in 1.1: Einträge nach Bezugsort gruppiert, Zwischensummen und Gesamtkosten, z. B. Eier: 8 × CHF 0.55 = CHF 4.40.
- Danach erscheint eine Bestätigung mit dem Dateinamen, z. B. «Einkaufsliste gespeichert in data/einkaufsliste.txt».
- Existiert die Datei schon, wird sie durch die aktuelle Einkaufsliste ersetzt.
- Ist nichts nachzukaufen, wird keine Datei geschrieben und es erscheint «Nichts nachzukaufen.».
- Kann die Datei nicht geschrieben werden, erscheint eine Fehlermeldung. Das Programm läuft weiter.

#### 2 Bestand anzeigen

##### 2.1 Anzeigen im Terminal

**Zuständig:** Timo

> As a household member, I want to view the current stock of all products in the terminal, so that I know which products and quantities I currently have.

**Akzeptanzkriterien**

- Der Bestand wird als Tabelle angezeigt mit den Spalten Nr, Name, Menge, Mindestmenge, Nachkaufmenge, Preis und Bezugsort.
- Die Produkte sind nach Name alphabetisch sortiert und nummeriert.
- Preise haben immer zwei Dezimalstellen, z. B. 2.40.
- Unter der Tabelle steht die Anzahl der Produkte, z. B. «5 Produkte».
- Ist der Bestand leer, erscheint «Der Bestand ist leer.».

##### 2.2 Bestand durchsuchen und filtern

**Zuständig:** Timo

> As a household member, I want to search and filter my stock by product name or store, so that I can quickly find a specific product in a long list.

**Akzeptanzkriterien**

- Die Suche nach dem Namen findet auch Teile des Namens. Die Suche nach «ei» findet Eier und Reis.
- Gross- und Kleinschreibung spielt keine Rolle. Die Suche nach «EI» findet dasselbe.
- Der Bestand kann nach Bezugsort gefiltert werden. Der Filter «Coop» zeigt nur Produkte von Coop. Auch hier spielt Gross- und Kleinschreibung keine Rolle.
- Die Treffer erscheinen in derselben Tabelle wie in 2.1.
- Gibt es keine Treffer, erscheint «Keine Produkte gefunden.».
- Bei einer leeren Eingabe wird erneut gefragt.

#### 3 Bestand verwalten

##### 3.1 Produkt verbrauchen

**Zuständig:** Maiu

> As a household member, I want to mark a product as consumed, so that the current stock is updated and the shopping list can be generated correctly.

**Akzeptanzkriterien**

- Ich wähle ein Produkt über seine Nummer in der angezeigten Bestandsliste und gebe die verbrauchte Menge ein.
- Eine ungültige Produktnummer wie 0 wird mit einer Meldung abgelehnt und es wird erneut gefragt.
- Die Menge sinkt um die verbrauchte Menge. Reis mit Menge 5 hat nach dem Verbrauch von 2 die Menge 3.
- Die Menge wird nie negativ. Bei Milch mit Menge 2 wird der Verbrauch von 5 mit einer Meldung abgelehnt, die Menge bleibt 2 und es wird erneut gefragt.
- Fällt die Menge unter die Mindestmenge, steht das Produkt sofort auf der Einkaufsliste. Kaffee mit Menge 1 und Mindestmenge 1 steht nach dem Verbrauch von 1 darauf.
- Eine ungültige Menge wie 0, -1 oder abc wird abgelehnt und es wird erneut gefragt.

##### 3.2 Produkt auffüllen / löschen

**Zuständig:** Maiu

> As a household manager, I want to refill or delete a product, so that I can keep my stock up to date and remove products I no longer need.

**Akzeptanzkriterien**

- Beim Auffüllen wird die eingegebene Menge zur Menge addiert. Milch mit Menge 2 hat nach dem Auffüllen von 4 die Menge 6.
- Liegt die Menge danach nicht mehr unter der Mindestmenge, verschwindet das Produkt von der Einkaufsliste.
- Eine ungültige Menge wie 0, -2 oder abc wird abgelehnt und es wird erneut gefragt.
- Vor dem Löschen erscheint eine Sicherheitsabfrage, z. B. Brot wirklich löschen? j/n.
- Bei der Antwort j wird das Produkt gelöscht und steht auch nicht mehr auf der Einkaufsliste. Bei n bleibt es erhalten. Bei jeder anderen Antwort wird erneut gefragt.
- Eine ungültige Produktnummer wie 0 wird mit einer Meldung abgelehnt und es wird erneut gefragt.

##### 3.3 Neues Produkt hinzufügen

**Zuständig:** Maiu

> As a household manager, I want to add a new product to my stock, so that I can keep track of products that I have at home.

**Akzeptanzkriterien**

- Ich gebe Name, Menge, Mindestmenge, Nachkaufmenge, Preis und Bezugsort ein.
- Das neue Produkt erscheint danach im Bestand.
- Ist die Menge kleiner als die Mindestmenge, steht das Produkt sofort auf der Einkaufsliste. Joghurt mit Menge 0 und Mindestmenge 2 steht darauf.
- Ein Name, der schon existiert, wird abgelehnt. «milch» gilt als gleich wie «Milch».
- Ungültige Werte wie eine negative Menge, die Nachkaufmenge 0, der Preis «gratis» oder ein leerer Name werden abgelehnt. Es wird erneut gefragt.

#### 4 Produkt bearbeiten

Die Stories 4.1 bis 4.3 haben denselben Ablauf zum Auswählen:

- Die Produkte werden nummeriert angezeigt wie in 2.1 und ich wähle eines über die Nummer.
- Danach wähle ich die Eigenschaft: 1 Mindestmenge, 2 Nachkaufmenge, 3 Preis, 4 Bezugsort.
- Eine ungültige Nummer wie 0 wird mit einer Meldung abgelehnt und es wird erneut gefragt.
- Mit der Eingabe «x» komme ich zurück ins Hauptmenü. Es wird nichts geändert.
- Ist der Bestand leer, erscheint «Der Bestand ist leer.».

##### 4.1 Mindest- und Nachkaufmenge

**Zuständig:** Timo

> As a household manager, I want to change a product’s minimum quantity and purchase quantity, so that the shopping list matches my consumption and the pack sizes I buy.

**Akzeptanzkriterien**

- Die neue Mindestmenge oder Nachkaufmenge wird gespeichert.
- Die Einkaufsliste wird danach neu berechnet. Kaffee mit Menge 1 steht nach dem Erhöhen der Mindestmenge von 1 auf 4 auf der Einkaufsliste.
- Mindestmenge und Nachkaufmenge müssen mindestens 1 sein.
- Ungültige Werte wie 0, -1, 2.5 oder abc werden mit einer Meldung abgelehnt und es wird erneut gefragt. Bis zu einer gültigen Eingabe bleibt der bisherige Wert.

##### 4.2 Preis

**Zuständig:** Timo

> As a household manager, I want to update a product’s price, so that the cost overview on the shopping list stays accurate when prices change.

**Akzeptanzkriterien**

- Der neue Preis wird gespeichert.
- Zwischensummen und Gesamtkosten der Einkaufsliste verwenden den neuen Preis. Steigt der Preis von Eiern mit Nachkaufmenge 8 von CHF 0.55 auf CHF 0.60, steigen die Kosten von CHF 4.40 auf CHF 4.80.
- Der Preis wird mit einem Punkt als Dezimaltrennzeichen eingegeben, z. B. 0.60.
- Ungültige Werte wie -1 oder teuer werden mit einer Meldung abgelehnt und es wird erneut gefragt. Bis zu einer gültigen Eingabe bleibt der bisherige Preis.

##### 4.3 Bezugsort

**Zuständig:** Timo

> As a household manager, I want to change a product’s store, so that the shopping list is grouped correctly by location when I buy something elsewhere.

**Akzeptanzkriterien**

- Der neue Bezugsort wird gespeichert.
- Die Einkaufsliste gruppiert das Produkt danach unter dem neuen Bezugsort. Wechselt Brot von Coop zu Migros, steht es in der Gruppe Migros.
- Ein bisher unbekannter Bezugsort erscheint als eigener Abschnitt auf der Einkaufsliste.
- Gross- und Kleinschreibung spielt keine Rolle. Wechselt Brot zu «migros», steht es in der Gruppe Migros.
- Ein leerer Bezugsort wird mit einer Meldung abgelehnt und es wird erneut gefragt. Bis zu einer gültigen Eingabe bleibt der bisherige Bezugsort.

#### 5 Datenhaltung & Programmablauf

##### 5.0 Hauptmenü

**Zuständig:** Lars

> As a household member, I want to choose every function from a numbered main menu, so that I can use the program without remembering commands.

**Akzeptanzkriterien**

- Nach dem Laden der Daten (5.1) wählt man die Rolle (Haushaltsmitglied, Einkäufer/in, Haushaltsverwalter/in). Danach erscheint das Hauptmenü dieser Rolle mit den Funktionen, die zur Rolle gehören (Tabelle «Rollen im Programm»), mit «r Rolle wechseln» und «0 Beenden».
- Die Eingabe einer Nummer startet die entsprechende Funktion. Die Nummern sind pro Rolle fortlaufend (1, 2, 3, …).
- Nach jeder Funktion erscheint das Hauptmenü erneut.
- Leerzeichen vor und nach der Eingabe werden ignoriert. « 7 » funktioniert wie «7».
- Eine ungültige Auswahl wie 99, -1, abc oder eine leere Eingabe wird mit «Ungültige Auswahl.» abgelehnt und das Menü erscheint erneut.
- Die Eingabe 0 beendet das Programm wie in 5.4.

##### 5.1 Daten beim Start laden

**Zuständig:** Lars

> As a household member, I want my saved products to be loaded automatically when the program starts, so that I can continue with my existing stock and shopping list without re-entering anything.

**Akzeptanzkriterien**

- Beim Start wird die Datei data/bestand.csv gelesen. Alle Produkte sind danach im Bestand.
- Das Programm meldet die Anzahl, z. B. «5 Produkte geladen».
- Existiert die Datei nicht, startet das Programm mit leerem Bestand und zeigt einen Hinweis, wie die Beispieldaten importiert werden können.
- Eine Zeile mit ungültigen Werten wird übersprungen, z. B. Brot;abc;2;2;3.20;Coop. Eine Meldung nennt die Zeilennummer. Die übrigen Zeilen werden geladen.
- Stimmen die Spaltennamen in der ersten Zeile nicht, erscheint eine Fehlermeldung. Das Programm startet nicht und die Datei bleibt unverändert.

##### 5.2 CSV importieren

**Zuständig:** Lars

> As a household manager, I want to import products from a CSV file, so that I can fill my stock quickly without entering every product manually.

**Akzeptanzkriterien**

- Ich gebe den Pfad einer CSV-Datei ein. Die gültigen Zeilen werden dem Bestand hinzugefügt.
- Die Datei hat die Spalten name;quantity;min_quantity;refill_quantity;price;store, wie bestand.csv.
- Ein relativer Pfad wird zuerst im aktuellen Ordner und dann im Projektordner gesucht, z. B. data/beispiel_bestand.csv.
- Ungültige Zeilen werden übersprungen. Die Meldung nennt Zeilennummer und Grund, z. B. «Zeile 3 übersprungen: Menge ist keine ganze Zahl».
- Ein Produkt, dessen Name schon im Bestand existiert, wird nicht überschrieben, sondern übersprungen.
- Am Ende erscheint eine Zusammenfassung, z. B. «3 importiert, 2 übersprungen».
- Wird die Datei nicht gefunden, erscheint eine Meldung. Das Programm läuft weiter.

##### 5.3 Eingaben validieren

**Zuständig:** Simon

> As a household member, I want invalid inputs (e.g. negative quantities, text instead of numbers, empty names) to be rejected with a clear message, so that my stock data stays consistent.

**Akzeptanzkriterien**

- Die Menge muss eine ganze Zahl ab 0 sein. 7 und 0 sind gültig, -3, 2.5 und abc nicht.
- Mindestmenge und Nachkaufmenge müssen ganze Zahlen ab 1 sein. 8 ist gültig, 0 nicht.
- Beim Verbrauchen und Auffüllen muss die Menge mindestens 1 sein.
- Der Preis muss eine Zahl ab 0 sein, mit Punkt als Dezimaltrennzeichen und höchstens zwei Nachkommastellen. 1.75 und 0 sind gültig, -1.50, 1,75, 1.999 und gratis nicht.
- Name und Bezugsort dürfen nicht leer sein und kein Semikolon enthalten. Leerzeichen am Anfang und Ende werden entfernt.
- Bei einer ungültigen Eingabe nennt die Meldung den Grund und die Frage wird erneut gestellt. Das gilt überall, wo Werte eingegeben werden.
- Mit der Eingabe «x» wird eine laufende Eingabe abgebrochen. Es wird nichts geändert und das Hauptmenü erscheint.
- Im Hauptmenü wird eine ungültige Auswahl wie 11 oder abc mit einer Meldung abgelehnt. Das Menü erscheint erneut.
- Das Programm stürzt bei ungültigen Eingaben nicht ab.

##### 5.4 Programm beenden

**Zuständig:** Maiu

> As a household member, I want to exit the program in a controlled way, so that all my changes are saved and no data is lost.

**Akzeptanzkriterien**

- Der Menüpunkt 0 «Beenden» schliesst das Programm.
- Vorher werden alle Produkte in data/bestand.csv gespeichert. Eine Bestätigung erscheint, z. B. «5 Produkte gespeichert».
- Beim nächsten Start sind alle Änderungen noch vorhanden. Milch mit Menge 6 hat auch nach dem Neustart die Menge 6.
- Ist der Bestand leer, enthält die Datei nur die Spaltennamen.
- Kann nicht gespeichert werden, erscheint eine Fehlermeldung und das Programm fragt, ob es trotzdem beenden soll.

---

## ✅ Projektanforderungen

Jede App muss die drei folgenden Kriterien erfüllen (siehe Projektrichtlinien auf Moodle).

### 1. Interaktive App (Konsoleneingabe)

Die App wird über ein nummeriertes Hauptmenü in der Konsole bedient (Story 5.0). Benutzerinnen und Benutzer können:

- den Bestand anzeigen, durchsuchen und filtern
- Produkte hinzufügen, verbrauchen, auffüllen, bearbeiten und löschen
- die Einkaufsliste anzeigen, exportieren und den Einkauf abschliessen
- Produkte aus einer CSV-Datei importieren

### 2. Datenvalidierung

Alle Eingaben werden geprüft (Story 5.3). Bei einer ungültigen Eingabe erscheint eine Meldung mit dem Grund und die Frage wird erneut gestellt.

| Eingabe | Gültig | Ungültig |
|---------|--------|----------|
| Menge | ganze Zahl von 0 bis 9999, z. B. `7`, `0` | `-3`, `2.5`, `+7`, `abc`, `10000` |
| Mindestmenge, Nachkaufmenge | ganze Zahl ab 1, z. B. `8` | `0` |
| Verbrauch | ganze Zahl von 1 bis zur vorhandenen Menge | `0`, `-1`, mehr als vorhanden |
| Auffüllen | ganze Zahl ab 1, die Gesamtmenge darf 9999 nicht übersteigen (9990 + 9 geht, + 10 nicht) | `0`, `-1`, zu viel |
| Preis | Zahl von 0 bis 9999.99 mit Punkt, höchstens 2 Nachkommastellen, z. B. `1.75`, `0` | `-1.50`, `1,75`, `1.999`, `1e2`, `gratis` |
| Name, Bezugsort | nicht leer, höchstens 40 Zeichen, kein `;`, keine Steuerzeichen | leere Eingabe, `Milch;Brot` |
| Produktnummer | Nummer aus der angezeigten Tabelle | `0`, zu hohe Nummer |
| Einkauf abschliessen | `alle` oder Nummern mit Komma, z. B. `1,3` | `0`, `1,,3`, `abc`, leere Eingabe |
| Rollenwahl, Hauptmenü | eine angezeigte Nummer, `r`, `0` | `99`, `abc`, leere Eingabe |
| Ja/Nein-Fragen (Löschen, Beenden) | `j`, `ja`, `n`, `nein` (Gross-/Kleinschreibung egal) | `abc`, leere Eingabe: es wird erneut gefragt |

Die Prüfungen sind in `einkaufsliste/utils/validation.py` zusammengefasst. Eine `check_*`-Funktion prüft einen Text und löst bei einem Fehler einen `ValueError` mit dem Grund aus:

```python
def check_int(text, label, minimum, maximum=MAX_QUANTITY):
    """Return text as a whole number between minimum and maximum."""
    text = text.strip()
    negative = text.startswith("-")
    digits = text[1:] if negative else text
    # Only plain numbers like 7 or -3; int() would also accept "+7" or "1_000".
    if not is_whole_number(digits):
        raise ValueError(f"{label} ist keine ganze Zahl.")
    value = -int(digits) if negative else int(digits)
    if value < minimum:
        raise ValueError(f"{label} muss mindestens {minimum} sein.")
    if value > maximum:
        raise ValueError(f"{label} darf höchstens {maximum} sein.")
    return value
```

Die passende `ask_*`-Funktion fragt so lange nach, bis die Eingabe gültig ist. Mit `x` wird abgebrochen (Rückgabe `None`):

```python
def ask_int(prompt, label, minimum, maximum=MAX_QUANTITY):
    """Ask until a whole number in the range is entered. Return None on cancel."""
    while True:
        text = input(prompt)
        if is_cancel(text):
            return None
        try:
            return check_int(text, label, minimum, maximum)
        except ValueError as error:
            print(error)
```

Dieselben `check_*`-Funktionen werden auch beim Laden von `bestand.csv` und beim CSV-Import verwendet. Ungültige Zeilen werden so mit Zeilennummer und Grund übersprungen.

### 3. Dateiverarbeitung

- **Ein- und Ausgabedatei:** `data/bestand.csv` enthält alle Produkte. Sie wird beim Start gelesen (5.1) und beim Beenden geschrieben (5.4). Diese Datei ist lokal und wird nicht ins Repository übernommen (`.gitignore`).
- **Beispieldaten:** `data/beispiel_bestand.csv` enthält die fünf Demo-Produkte. Beim ersten Start gibt es noch keine `bestand.csv`; die Beispieldaten werden als Haushaltsverwalter/in über «CSV importieren» geladen.
  ```
  name;quantity;min_quantity;refill_quantity;price;store
  Milch;2;3;6;1.75;Migros
  Brot;1;2;2;3.20;Coop
  ```
- **Eingabedatei:** eine beliebige CSV-Datei im selben Format für den Import (5.2).
- **Ausgabedatei:** `data/einkaufsliste.txt` enthält die exportierte Einkaufsliste, gruppiert nach Bezugsort mit Zwischensummen und Gesamtkosten (1.3).

Beispiel von `einkaufsliste.txt` mit den Beispieldaten:

```text
Einkaufsliste

Coop
  Brot: 2 × CHF 3.20 = CHF 6.40
  Eier: 8 × CHF 0.55 = CHF 4.40
  Zwischensumme: CHF 10.80

Migros
  Milch: 6 × CHF 1.75 = CHF 10.50
  Zwischensumme: CHF 10.50

Gesamtkosten: CHF 21.30
```

Fehler beim Lesen und Schreiben werden einzeln abgefangen, damit die Meldung den genauen Grund nennt:

| Fehler | Meldung |
|--------|---------|
| `FileNotFoundError` | Datei nicht gefunden (beim Start: leerer Bestand mit Hinweis) |
| `PermissionError` | Keine Berechtigung, evtl. schreibgeschützt oder in einem anderen Programm (z. B. Excel) geöffnet |
| `UnicodeDecodeError` | Datei ist nicht als UTF-8 gespeichert |
| `csv.Error` | Datei ist keine gültige CSV-Datei |
| `HeaderError` (eigene Klasse) | Spaltennamen stimmen nicht |
| `OSError` | übrige Lese- oder Schreibfehler, mit der Fehlerbeschreibung |

Das Programm stürzt dabei nicht ab.

#### Wo werden die Dateien angelegt?

Alle Dateien liegen im Ordner `data/` des Projekts. Das Programm findet
diesen Ordner selbst (relativ zum Programmcode). Es spielt deshalb keine
Rolle, aus welchem Ordner du `main.py` startest.

| Datei | Wann wird sie angelegt oder geändert? | Im Repository? |
|-------|----------------------------------------|----------------|
| `data/beispiel_bestand.csv` | Wird nie vom Programm verändert. Sie enthält die fünf Demo-Produkte. | ja |
| `data/bestand.csv` | Wird beim **Beenden** (Menüpunkt 0, auch bei Ctrl+C) angelegt oder überschrieben. Beim nächsten Start wird sie gelesen. Beim allerersten Start gibt es sie noch nicht, das Programm startet dann mit leerem Bestand. | nein (`.gitignore`) |
| `data/einkaufsliste.txt` | Wird bei **«Einkaufsliste exportieren»** (Rolle Einkäufer/in) angelegt. Eine bestehende Datei wird ersetzt. Ist nichts nachzukaufen, wird keine Datei geschrieben. | nein (`.gitignore`) |
| CSV-Datei für den Import | Wird nur gelesen («CSV importieren») und nie verändert. Sie kann irgendwo liegen. Ein relativer Pfad wird zuerst im aktuellen Ordner, dann im Projektordner gesucht, z. B. `data/beispiel_bestand.csv`. | beliebig |

Das heisst: Änderungen am Bestand gehen erst in `data/bestand.csv`, wenn das
Programm über Menüpunkt 0 beendet wird. Ein einmal erzeugtes
`data/bestand.csv` kann gelöscht werden, um mit einem leeren Bestand oder
mit den Beispieldaten neu zu beginnen.

## ⚙️ Umsetzung

### Technologie

- Python 3.x
- Umgebung: GitHub Codespaces
- Keine externen Bibliotheken

### 📂 Repository-Struktur

```text
gruppe-g/
├── main.py                  # Einstiegspunkt: ruft nur app.run() auf
├── einkaufsliste/           # Paket mit allen Modulen (jeder Ordner hat eine __init__.py)
│   ├── __init__.py
│   ├── app.py               # Programmablauf: laden, Menü, speichern (5.1, 5.4)
│   ├── roles.py             # Rollenwahl beim Start
│   ├── menu.py              # Hauptmenü pro Rolle und Beenden mit Speichern (5.0, 5.4)
│   ├── storage.py           # CSV laden/speichern/importieren (5.1, 5.2, 5.4)
│   ├── features/            # ein Modul pro Funktionsbereich
│   │   ├── __init__.py
│   │   ├── shopping_list.py # Einkaufsliste anzeigen, abschliessen, exportieren (1.1–1.3)
│   │   └── stock.py         # Bestand anzeigen, suchen, hinzufügen, verbrauchen,
│   │                        # auffüllen/löschen und bearbeiten (2.x, 3.x, 4.x)
│   └── utils/               # Hilfsfunktionen ohne Fachlogik
│       ├── __init__.py
│       └── validation.py    # Eingaben prüfen und erneut fragen (5.3)
├── data/
│   ├── beispiel_bestand.csv # Demo-Daten (im Repository)
│   ├── bestand.csv          # eigener Bestand (lokal, nicht im Repository)
│   └── einkaufsliste.txt    # exportierte Einkaufsliste (lokal)
└── README.md                # diese Dokumentation
```

Jedes Modul hat eine klar abgegrenzte Aufgabe: `features/` enthält die Funktionen der User Stories, `utils/` allgemeine Hilfen, `storage.py` den Dateizugriff. `main.py` hängt nur von `app.py` ab; Laden und Speichern sind in `storage.py` gekapselt. `menu.py` kennt nur die Funktionen der anderen Module und ruft sie über die Liste `MENU_ITEMS` auf. Alle Funktionen, die den Bestand verändern, bekommen die Produktliste als Parameter.

### Programmstruktur und Ablauf

`main.py` startet nur `app.run()`. Von dort läuft das Programm in drei Schritten:

```text
main.py
  └─ app.run()
       1. storage.load_stock()      bestand.csv lesen (5.1)
       2. menu.run_menu(products)   Rolle wählen, Hauptmenü der Rolle, bis «0 Beenden» gewählt wird (5.0)
            └─ ruft je nach Eingabe eine Funktion aus features/ oder storage.py auf
       3. storage.save_stock()      beim Beenden speichern (5.4)
```

Die Module hängen in einer Richtung voneinander ab. Tiefere Schichten kennen die höheren nicht:

```text
app ──► menu ──► features (stock, shopping_list) ──► storage ──► utils (validation)
```

- `utils/validation.py` kennt nur sich selbst und kann überall verwendet werden.
- `storage.py` kennt den Dateiaufbau (Spalten, Pfade) und nutzt die Validierung zum Prüfen jeder Zeile.
- `features/` enthält die Logik der User Stories. Jede Funktion bekommt die Produktliste als Parameter, es gibt keine globalen Variablen für den Bestand.
- `menu.py` verbindet Menüpunkte mit Funktionen und erlaubten Rollen über die Liste `MENU_ITEMS`. Die Nummern werden pro Rolle automatisch vergeben. Ein neuer Menüpunkt braucht dort nur eine neue Zeile.
- `roles.py` fragt beim Start nach der Rolle.

### Rollen im Programm

Nach dem Start wählt man eine Rolle. Jede Rolle sieht nur die Funktionen, die zu ihren User Stories gehören. Mit `r` wechselt man die Rolle, ohne das Programm zu beenden. Es gibt keine Passwörter: Die Rolle dient der Übersicht, nicht der Sicherheit.

| Funktion | Haushaltsmitglied | Einkäufer/in | Haushaltsverwalter/in |
|----------|:-:|:-:|:-:|
| Bestand anzeigen und durchsuchen (2.1, 2.2) | ✅ | ✅ | ✅ |
| Produkt verbrauchen (3.1) | ✅ | | |
| Einkaufsliste anzeigen (1.1) | | ✅ | ✅ |
| Einkauf abschliessen (1.2) | | ✅ | |
| Einkaufsliste exportieren (1.3) | | ✅ | |
| Neues Produkt, auffüllen/löschen, bearbeiten (3.2, 3.3, 4.x) | | | ✅ |
| CSV importieren (5.2) | | | ✅ |

### Datenstruktur

Ein Produkt ist ein **Dictionary** mit sechs Schlüsseln. Schlüssel, CSV-Spalten, Funktionsnamen und Kommentare sind einheitlich englisch; die Texte für die Benutzerinnen und Benutzer sind deutsch, der Bestand eine **Liste** solcher Dictionaries:

```python
products = [
    {"name": "Milch", "quantity": 2, "min_quantity": 3, "refill_quantity": 6, "price": 1.75, "store": "Migros"},
    {"name": "Brot", "quantity": 1, "min_quantity": 2, "refill_quantity": 2, "price": 3.20, "store": "Coop"},
]
```

| Schlüssel | Typ | Bedeutung |
|-----------|-----|-----------|
| `name` | `str` | eindeutiger Produktname (Gross-/Kleinschreibung egal) |
| `quantity` | `int` | Menge: aktuell vorhandene Menge (ab 0) |
| `min_quantity` | `int` | Mindestmenge: unter diesem Wert kommt das Produkt auf die Einkaufsliste (ab 1) |
| `refill_quantity` | `int` | Nachkaufmenge: Menge, die pro Einkauf gekauft wird (ab 1) |
| `price` | `float` | Preis: Stückpreis in CHF, höchstens 2 Nachkommastellen. Beträge werden auf 2 Stellen gerundet. `float` genügt hier, weil alle Preise höchstens 2 Nachkommastellen haben und die Summen klein sind (`Decimal` wäre für grosse Beträge genauer) |
| `store` | `str` | Bezugsort: Laden, in dem das Produkt gekauft wird |

Die Einkaufsliste wird nicht gespeichert, sondern jedes Mal aus dem Bestand berechnet (`quantity < min_quantity`). So ist sie immer aktuell.

### Programm starten

1. Repository in **GitHub Codespaces** öffnen
2. **Terminal** öffnen
3. Ausführen:
   ```bash
   python3 main.py
   ```
4. Beim ersten Start die Rolle **3 Haushaltsverwalter/in** wählen, dort «CSV importieren» wählen und `data/beispiel_bestand.csv` eingeben, um die Beispieldaten zu laden.

### Verwendete Bibliotheken

| Modul | Verwendung |
|-------|------------|
| `csv` (Standardbibliothek) | Lesen und Schreiben von `bestand.csv` und Import-Dateien mit `;` als Trennzeichen. `csv.reader` und `csv.writer` kümmern sich um das korrekte Aufteilen der Zeilen. |
| `pathlib` (Standardbibliothek) | Dateipfade relativ zum Projektordner bilden, damit `data/` gefunden wird, egal aus welchem Ordner das Programm gestartet wird. |

Weitere Bibliotheken werden nicht benötigt.

### Testfälle

Diese Fälle haben wir vor der Abgabe von Hand geprüft:

| Test | Erwartetes Ergebnis |
|------|---------------------|
| Normaler Start | Nach dem Import der Beispieldaten und Neustart: «5 Produkte geladen». |
| Fehlende `bestand.csv` | Start mit leerem Bestand und Hinweis auf die Beispieldaten. |
| Alte Datei mit deutschen Spaltennamen | Fehlermeldung mit den erwarteten Spaltennamen, Programm startet nicht. |
| Ungültige Zeichenkodierung in `bestand.csv` | Fehlermeldung, Programm startet nicht, kein Absturz. |
| Einkaufsliste | Milch, Brot und Eier erscheinen, Kaffee und Reis nicht. Gesamtkosten CHF 21.30. |
| Einkauf abschliessen | Nur ausgewählte Nummern werden aufgefüllt. |
| Ungültige Auswahl | `0`, zu hohe Nummer, Buchstaben und leere Eingabe werden abgelehnt. |
| Verbrauch | Mehr als die vorhandene Menge wird abgelehnt, Bestand wird nie negativ. |
| Doppelte Produkte | `milch` wird neben `Milch` nicht angelegt und nicht importiert. |
| Preis | `1.999`, `1e2`, `1,75`, `-1` und `10000` werden abgelehnt. |
| Ganze Zahlen | `+7`, `1_000`, `2.5` und `²` werden abgelehnt. |
| CSV-Import | Gültige Zeilen werden importiert, ungültige und doppelte gezählt und übersprungen. |
| Rolle wählen | Jede Rolle sieht nur ihre Menüpunkte. Eine ungültige Rollenwahl wird abgelehnt. |
| Auffüllen über 9999 | Menge 9990: Auffüllen mit 9 geht, mit 10 wird abgelehnt. |
| Einkauf über 9999 | Passt ein gewähltes Produkt nicht, wird nichts geändert und neu gefragt. |
| Ja/Nein-Frage mit `ja`, `abc`, leer | `ja` gilt als Ja, sonst wird erneut gefragt. |
| Leere CSV-Datei | Beim Start: leerer Bestand. Beim Import: «Die Datei enthält keine Produkte.» |
| Speichern und Neustart | Änderung bleibt nach Menüpunkt 0 und Neustart erhalten. |
| Speicherfehler | Bei schreibgeschützter `bestand.csv` fragt das Programm «Trotzdem beenden? j/n», bei `n` läuft das Menü weiter. |
| Abbruch mit Ctrl+C | Der Bestand wird trotzdem gespeichert. |

## 🧭 Arbeitsweise und Standards

### Ablauf im Team (Git und Pull Requests)

- Der Branch `main` enthält den lauffähigen Stand. Es wird nicht direkt auf `main` gearbeitet.
- Pro User Story (oder kleiner Gruppe von Stories) gibt es einen eigenen Branch, z. B. `export-to-txt`, `validierungen` oder `user-story-5-2`.
- Ist eine Story fertig, wird ein **Pull Request** auf `main` geöffnet und nach dem Merge der Branch nicht weiterverwendet. Bisher sind so 12 Pull Requests entstanden.
- Jede Person arbeitet an den Stories aus der Tabelle unter «Team und Beiträge», dadurch gibt es kaum Konflikte zwischen den Branches.
- Commit-Nachrichten beschreiben kurz, was geändert wurde, z. B. «add saving in csv».
- Vor dem Merge wird das Programm von Hand mit den Akzeptanzkriterien der Story ausprobiert (Testfälle weiter unten).

### Code-Standards

- **Docstring bei jeder Funktion und jedem Modul:** Eine Zeile sagt, was die Funktion macht und was sie zurückgibt, z. B. `"""Return text as a price from 0 to MAX_PRICE with max. 2 decimals."""`. Bei Funktionen mit Sonderfällen folgt eine kurze Erklärung. Die Docstrings verweisen auf die Story, z. B. `(Story 5.4)`. Aktuell haben alle 46 Funktionen und Klassen einen Docstring.
- **Dokumentation mit `pydoc`:** Weil jede Funktion einen Docstring hat, kann die Dokumentation direkt angezeigt oder als HTML erzeugt werden:
  ```bash
  python3 -m pydoc einkaufsliste.utils.validation   # ein Modul im Terminal anzeigen
  python3 -m pydoc -w einkaufsliste.storage         # HTML-Datei erzeugen
  ```
- **Sprache:** Eine klare Regel: *Was die Benutzerin oder der Benutzer sieht, ist deutsch. Alles im Code ist englisch.*

  | Bereich | Sprache | Beispiel |
  |---------|---------|----------|
  | Menüs, Fragen, Meldungen, Fehlertexte, Tabellenüberschriften | Deutsch | `"Ungültige Auswahl."` |
  | Funktions-, Variablen-, Parameter- und Klassennamen | Englisch | `get_shopping_items`, `min_quantity` |
  | Dictionary-Schlüssel und CSV-Spalten | Englisch | `"refill_quantity"`, `name;quantity;min_quantity;...` |
  | Kommentare und Docstrings | Englisch | `Return the products to buy` |
  | Dateien, die in den User Stories vorgegeben sind | Deutsch | `bestand.csv`, `einkaufsliste.txt` |
  | Python-Dateien und Unterordner | Englisch | `shopping_list.py`, `features/` |

  Der Name der App («Automatische Einkaufsliste») und das Paket `einkaufsliste/` bleiben deutsch.
- **Namen:** `snake_case` für Funktionen, Variablen und Dateien, `GROSSBUCHSTABEN` für Konstanten (z. B. `MAX_QUANTITY`). Bezeichner beschreiben, was sie enthalten oder tun (`find_product`, nicht `fp`).
- **Kommentare:** Sie erklären das *Warum* bei kniffligen Stellen (z. B. warum `isdigit()` allein nicht reicht), nicht das Offensichtliche.
- **PEP 8:** Wir halten uns an die wichtigsten Punkte des PEP-8-Styleguides: 4 Leerzeichen pro Einrückung (keine Tabs), höchstens 79 Zeichen pro Zeile und 72 Zeichen in Kommentaren und Docstrings, zwei Leerzeilen zwischen Funktionen, Imports am Dateianfang (Standardbibliothek vor eigenen Modulen, ein Import pro Zeile), `snake_case` und `GROSSBUCHSTABEN` für Konstanten, keine unnötigen Leerzeichen, spezifische Exceptions statt `except:` und `if __name__ == "__main__":` im Startskript. Jede Funktion macht eine Sache.
- **Automatische Prüfung mit `pycodestyle`:** Der Code wird mit dem Werkzeug `pycodestyle` geprüft. Das Ergebnis ist ohne Meldungen:
  ```bash
  pip install pycodestyle
  pycodestyle main.py einkaufsliste
  ```
  Die 72 Zeichen für Kommentare und Docstrings prüft `pycodestyle` nicht, diese Grenze haben wir mit einem kleinen Skript kontrolliert.
- **Wiederverwendung:** Prüfungen stehen nur in `validation.py`. Dieselben `check_*`-Funktionen werden von der Eingabe, vom Laden und vom Import benutzt.
- **Fehlerbehandlung:** Ungültige Eingaben lösen einen `ValueError` mit Begründung aus. Dateifehler werden einzeln abgefangen (`FileNotFoundError`, `PermissionError`, `UnicodeDecodeError`, `csv.Error`). Das Programm stürzt nicht ab.
- **Standardbibliothek:** Es werden keine externen Bibliotheken verwendet.

## 👥 Team und Beiträge

| Name | Verantwortlich für |
|------|--------------------|
| Simon | 1.1 Einkaufsliste anzeigen, 1.2 Einkauf abschliessen, 5.3 Eingaben validieren |
| Lars | 1.3 Einkaufsliste exportieren, 5.0 Hauptmenü, 5.1 Daten beim Start laden, 5.2 CSV importieren |
| Timo | 2.1 Anzeigen im Terminal, 2.2 Bestand durchsuchen und filtern, 4.1 Mindest- und Nachkaufmenge, 4.2 Preis, 4.3 Bezugsort |
| Maiu | 3.1 Produkt verbrauchen, 3.2 Produkt auffüllen / löschen, 3.3 Neues Produkt hinzufügen, 5.4 Programm beenden |

## 🤖 Einsatz von KI

Gemäss den Projektrichtlinien setzen wir KI nur unterstützend ein:

- beim Aufbau und Formulieren dieses README
- zum Verständnis einzelner Code-Teile, z. B. für Erklärungen und bei Fehlersuche
- beim Erfassen und Formulieren der Kommentare und Docstrings
- beim Überprüfen der Codestandards: Der Code wurde mit KI-Unterstützung gegen die PEP-8-Regeln geprüft.

Den Programmcode schreiben wir selbst. Wir verstehen den Code und können ihn erklären.

## 📝 Lizenz

Dieses Projekt ist ausschliesslich für **Lehrzwecke** im Modul Grundlagen Programmieren entstanden.
