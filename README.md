# 🛒 Automatische Einkaufsliste (Console)

> 🚧 Grundaufbau nach der PizzaRP-Vorlage. Abschnitte mit 🚧 sind noch offen und werden vor der Abgabe ergänzt oder entfernt.

Kommandozeilen-App in Python für das Modul Grundlagen Programmieren (FHNW, HS26). Die App verwaltet den Vorrat eines Haushalts und erstellt daraus automatisch eine Einkaufsliste mit Kosten pro Laden.

## 📝 Analyse

**Problem**

> 🚧 Beschreibt in 2–3 Sätzen das Problem aus dem Alltag (WAS, nicht WIE). Hilfsfragen: Was geht heute schief, wenn man ohne App einkauft? Was vergisst man, was kauft man doppelt, was kostet es?

**Szenario**

> 🚧 Beschreibt, wann und wie jemand die App benutzt. Hilfsfrage: Was passiert vom Verbrauch eines Produkts bis zum Abschluss des Einkaufs?

### 👤 Rollen

Die Stories unterscheiden drei Rollen. Eine Person kann mehrere Rollen haben.

| Rolle | Beschreibung |
|-------|--------------|
| **Haushaltsmitglied** (household member) | Lebt im Haushalt, verbraucht Produkte, trägt den Verbrauch ein und schaut nach, was noch da ist. |
| **Einkäufer/in** (shopper) | Erledigt den Einkauf, braucht die Einkaufsliste mit den Kosten pro Laden und bestätigt nach dem Einkauf, was gekauft wurde. |
| **Haushaltsverwalter/in** (household manager) | Pflegt die Produktdaten (neue Produkte, Mindest- und Nachkaufmengen, Preise, Bezugsorte) und importiert Daten aus Dateien. |

### 📖 User Stories

Alle Preise sind in Schweizer Franken (CHF) und gelten pro Stück. Die Beispiele in den Akzeptanzkriterien verwenden diese Produkte aus `bestand.csv`:

| Name | Menge | Mindestmenge | Nachkaufmenge | Preis | Bezugsort |
|------|------:|-------------:|--------------:|------:|-----------|
| Milch | 2 | 3 | 6 | 1.75 | Migros |
| Brot | 1 | 2 | 2 | 3.20 | Coop |
| Eier | 2 | 4 | 8 | 0.55 | Coop |
| Reis | 5 | 2 | 2 | 2.40 | Migros |
| Kaffee | 1 | 1 | 1 | 6.90 | Migros |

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

- Die Einkaufsliste wird in die Datei «einkaufsliste.txt» geschrieben.
- Die Datei enthält dieselben Angaben wie die Anzeige in 1.1: Einträge nach Bezugsort gruppiert, Zwischensummen und Gesamtkosten, z. B. Eier: 8 × CHF 0.55 = CHF 4.40.
- Danach erscheint eine Bestätigung mit dem Dateinamen, z. B. «Einkaufsliste gespeichert in einkaufsliste.txt».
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
- Bei der Antwort j wird das Produkt gelöscht und steht auch nicht mehr auf der Einkaufsliste. Bei jeder anderen Antwort bleibt es erhalten.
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

- Nach dem Laden der Daten (5.1) erscheint das Hauptmenü mit diesen Punkten: 1 Bestand anzeigen, 2 Bestand durchsuchen, 3 Neues Produkt hinzufügen, 4 Produkt verbrauchen, 5 Produkt auffüllen / löschen, 6 Produkt bearbeiten, 7 Einkaufsliste anzeigen, 8 Einkauf abschliessen, 9 Einkaufsliste exportieren, 10 CSV importieren, 0 Beenden.
- Die Eingabe einer Nummer startet die entsprechende Funktion. Die Eingabe 7 zeigt die Einkaufsliste wie in 1.1.
- Nach jeder Funktion erscheint das Hauptmenü erneut.
- Leerzeichen vor und nach der Eingabe werden ignoriert. « 7 » funktioniert wie «7».
- Eine ungültige Auswahl wie 11, -1, abc oder eine leere Eingabe wird mit «Ungültige Auswahl.» abgelehnt und das Menü erscheint erneut.
- Die Eingabe 0 beendet das Programm wie in 5.4.

##### 5.1 Daten beim Start laden

**Zuständig:** Lars

> As a household member, I want my saved products to be loaded automatically when the program starts, so that I can continue with my existing stock and shopping list without re-entering anything.

**Akzeptanzkriterien**

- Beim Start wird die Datei bestand.csv gelesen. Alle Produkte sind danach im Bestand.
- Das Programm meldet die Anzahl, z. B. «5 Produkte geladen».
- Existiert die Datei nicht, startet das Programm mit leerem Bestand und zeigt einen Hinweis.
- Eine Zeile mit ungültigen Werten wird übersprungen, z. B. Brot;abc;2;2;3.20;Coop. Eine Meldung nennt die Zeilennummer. Die übrigen Zeilen werden geladen.
- Stimmen die Spaltennamen in der ersten Zeile nicht, erscheint eine Fehlermeldung. Das Programm startet nicht und die Datei bleibt unverändert.

##### 5.2 CSV importieren

**Zuständig:** Lars

> As a household manager, I want to import products from a CSV file, so that I can fill my stock quickly without entering every product manually.

**Akzeptanzkriterien**

- Ich gebe den Pfad einer CSV-Datei ein. Die gültigen Zeilen werden dem Bestand hinzugefügt.
- Die Datei hat die Spalten name;menge;mindestmenge;nachkaufmenge;preis;bezugsort, wie bestand.csv.
- Ungültige Zeilen werden übersprungen. Die Meldung nennt Zeilennummer und Grund, z. B. «Zeile 3: Menge ist keine ganze Zahl».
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
- Der Preis muss eine Zahl ab 0 sein, mit Punkt als Dezimaltrennzeichen. 1.75 und 0 sind gültig, -1.50, 1,75 und gratis nicht.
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
- Vorher werden alle Produkte in bestand.csv gespeichert. Eine Bestätigung erscheint, z. B. «5 Produkte gespeichert».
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
| Menge | ganze Zahl ab 0, z. B. `7`, `0` | `-3`, `2.5`, `abc` |
| Mindestmenge, Nachkaufmenge | ganze Zahl ab 1, z. B. `8` | `0` |
| Verbrauch, Auffüllen | ganze Zahl ab 1 | `0`, `-1` |
| Preis | Zahl ab 0 mit Punkt, z. B. `1.75`, `0` | `-1.50`, `1,75`, `gratis` |
| Name, Bezugsort | nicht leer, kein `;` | leere Eingabe |
| Hauptmenü | `0` bis `10` | `11`, `abc` |

> 🚧 Nach der Umsetzung: kurze Code-Ausschnitte der Validierung einfügen, wie in der PizzaRP-Vorlage.

### 3. Dateiverarbeitung

- **Ein- und Ausgabedatei:** `bestand.csv` enthält alle Produkte. Sie wird beim Start gelesen (5.1) und beim Beenden geschrieben (5.4).
  ```
  name;menge;mindestmenge;nachkaufmenge;preis;bezugsort
  Milch;2;3;6;1.75;Migros
  Brot;1;2;2;3.20;Coop
  ```
- **Eingabedatei:** eine beliebige CSV-Datei im selben Format für den Import (5.2).
- **Ausgabedatei:** `einkaufsliste.txt` enthält die exportierte Einkaufsliste, gruppiert nach Bezugsort mit Zwischensummen und Gesamtkosten (1.3).

> 🚧 Nach der Umsetzung: ein Beispiel von `einkaufsliste.txt` einfügen.

## ⚙️ Umsetzung

### Technologie

- Python 3.x
- Umgebung: GitHub Codespaces
- Keine externen Bibliotheken

### 📂 Repository-Struktur

> 🚧 Anpassen, sobald die Dateien feststehen.

```text
automatische-einkaufsliste/
├── main.py              # Hauptprogramm mit Hauptmenü
├── bestand.csv          # gespeicherter Bestand (Ein- und Ausgabedatei)
├── einkaufsliste.txt    # Beispiel einer exportierten Einkaufsliste
├── docs/                # optional: Screenshots, Präsentation
└── README.md            # diese Dokumentation
```

### Datenstruktur

> 🚧 Im Team festlegen und hier dokumentieren. Vorschlag: Ein Produkt ist ein Dictionary, der Bestand eine Liste davon.

```python
{"name": "Milch", "menge": 2, "mindestmenge": 3, "nachkaufmenge": 6, "preis": 1.75, "bezugsort": "Migros"}
```

### Programm starten

1. Repository in **GitHub Codespaces** öffnen
2. **Terminal** öffnen
3. Ausführen:
   ```bash
   python3 main.py
   ```

### Verwendete Bibliotheken

> 🚧 Nur Module aus der Standardbibliothek eintragen, die ihr tatsächlich verwendet (z. B. `os`), mit kurzer Begründung.

## 👥 Team und Beiträge

| Name | Verantwortlich für |
|------|--------------------|
| Simon | 1.1 Einkaufsliste anzeigen, 1.2 Einkauf abschliessen, 5.3 Eingaben validieren |
| Lars | 1.3 Einkaufsliste exportieren, 5.0 Hauptmenü, 5.1 Daten beim Start laden, 5.2 CSV importieren |
| Timo | 2.1 Anzeigen im Terminal, 2.2 Bestand durchsuchen und filtern, 4.1 Mindest- und Nachkaufmenge, 4.2 Preis, 4.3 Bezugsort |
| Maiu | 3.1 Produkt verbrauchen, 3.2 Produkt auffüllen / löschen, 3.3 Neues Produkt hinzufügen, 5.4 Programm beenden |

> 🚧 Nachnamen ergänzen, falls gewünscht.

## 🤖 Einsatz von KI

Gemäss den Projektrichtlinien setzen wir KI nur unterstützend ein:

- beim Aufbau und Formulieren dieses README
- zum Verständnis einzelner Code-Teile, z. B. für Erklärungen und bei Fehlersuche

Den Programmcode schreiben wir selbst. Wir verstehen den Code und können ihn erklären.

## 📝 Lizenz

Dieses Projekt ist ausschliesslich für **Lehrzwecke** im Modul Grundlagen Programmieren entstanden.
