import ShoppingList
import Menu

def main():
    stock = [] 

    while True:
        Menu.showMenue()
        choice = input("Choose: ").strip()

        if choice == "1":
            print("TODO: Einkaufsliste anzeigen")
        elif choice == "2":
            ShoppingList.showStock(stock)
        elif choice == "3":
            print("TODO: Produkt verbrauchen")
        elif choice == "4":
            print("TODO: Produkt auffüllen / löschen")
        elif choice == "5":
            print("TODO: Neues Produkt hinzufügen")
        elif choice == "6":
            print("TODO: Produkt bearbeiten")
        elif choice == "7":
            print("!")
            break
        else:
            print("Ungültige Eingabe, bitte 1-7 wählen.")


main()