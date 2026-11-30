
# ------------------------------------------
# Wiederverwendbare Funktionen
# ------------------------------------------

def Ganze_Zahl_eingeben(Frage):
    while True:
        Eingabe = input(Frage)

        if Eingabe.isdigit() and int(Eingabe) > 0:
            return int(Eingabe)
        else:
            print("Bitte geben Sie eine positive ganze Zahl ein.")


def Betrag_eingeben(Frage, Leer_erlaubt=False):
    while True:
        Eingabe = input(Frage)

        if Eingabe == "" and Leer_erlaubt:
            return 0

        try:
            Betrag = float(Eingabe.replace(",", "."))

            if Betrag >= 0:
                return Betrag
            else:
                print("Der Betrag darf nicht negativ sein.")

        except ValueError:
            print("Bitte einen gültigen Betrag eingeben.")


def Auswahl_eingeben(Frage, Optionen):
    while True:
        Eingabe = input(Frage).lower().strip()

        if Eingabe in Optionen:
            return Eingabe
        else:
            print("Bitte eine gültige Auswahl eingeben:", Optionen)


def Normalpreis_berechnen(Preis, Halbtax):
    if Halbtax == "ja":
        return Preis * 2
    else:
        return Preis


def Anzahl_Fahrten_berechnen(Haeufigkeit, Zeitraum, Monate):
    if Zeitraum == "w":
        return Haeufigkeit * (52 / 12) * Monate
    else:
        return Haeufigkeit * Monate


def Fahrtkosten_berechnen(Anzahl_Fahrten, Preis):
    return Anzahl_Fahrten * Preis


# ------------------------------------------
# US1 und US3: Strecke erfassen
# ------------------------------------------

def Strecke_erfassen():

    # US1: Start- und Zielpunkt
    Startpunkt = input("Geben Sie Ihren Startpunkt ein: ")
    Zielpunkt = input("Geben Sie Ihren Zielpunkt ein: ")

    # US3: Häufigkeit
    Haeufigkeit = Ganze_Zahl_eingeben(
        "Wie oft fahren Sie diese Strecke? (Nur Zahl): "
    )

    # US3: Zeitraum
    Zeitraum = Auswahl_eingeben(
        "Pro Woche oder Monat? (w/m): ",
        ["w", "m"]
    )

    # US3: Reisedauer
    Monate = int(Auswahl_eingeben(
        "Wie viele Monate pro Jahr? (1/3/6/9/12): ",
        ["1", "3", "6", "9", "12"]
    ))

    # US3: Ticketpreis
    Preis = Betrag_eingeben(
        "Preis pro Hin- und Rückfahrt in CHF: "
    )

    # US3: Halbtax
    Halbtax = Auswahl_eingeben(
        "Ist das bereits ein Halbtax-Preis? (ja/nein): ",
        ["ja", "nein"]
    )

    # Berechnungen
    Normalpreis = Normalpreis_berechnen(Preis, Halbtax)

    Anzahl_Fahrten = Anzahl_Fahrten_berechnen(
        Haeufigkeit, Zeitraum, Monate
    )

    Kosten = Fahrtkosten_berechnen(
        Anzahl_Fahrten, Normalpreis
    )

    return [
        Startpunkt,
        Zielpunkt,
        Haeufigkeit,
        Zeitraum,
        Monate,
        Normalpreis,
        Kosten
    ]


# ------------------------------------------
# Strecken anzeigen
# ------------------------------------------

def Strecken_anzeigen(Strecken):

    print("\nIhre erfassten Verbindungen:")

    for Nummer, Strecke in enumerate(Strecken, 1):

        print("\nRoute", Nummer)
        print("Von:", Strecke[0])
        print("Nach:", Strecke[1])

        if Strecke[3] == "w":
            Zeitraum = "Woche"
        else:
            Zeitraum = "Monat"

        print("Häufigkeit:", Strecke[2], "pro", Zeitraum)
        print("Monate:", Strecke[4])
        print("Normalpreis: CHF", round(Strecke[5], 2))
        print("Fahrtkosten: CHF", round(Strecke[6], 2))


# ------------------------------------------
# Gesamtkosten berechnen
# ------------------------------------------

def Gesamtkosten_berechnen(Strecken, Reisebudget):

    Gesamtkosten = 0

    for Strecke in Strecken:
        Gesamtkosten = Gesamtkosten + Strecke[6]

    Gesamtkosten = Gesamtkosten + Reisebudget

    return Gesamtkosten


# ------------------------------------------
# Hauptprogramm
# ------------------------------------------

def Hauptprogramm():

    Strecken = []
    Weitere_Strecke = "ja"

    while Weitere_Strecke == "ja":

        Strecke = Strecke_erfassen()
        Strecken.append(Strecke)

        print("\nRoute", len(Strecken))
        print("Von:", Strecke[0])
        print("Nach:", Strecke[1])
        print("Hin- und Rückfahrten:", Strecke[2])
        print("Normalpreis: CHF", round(Strecke[5], 2))

        # US1: Weitere Strecke hinzufügen
        Weitere_Strecke = Auswahl_eingeben(
            "\nWeitere Strecke hinzufügen? (ja/nein): ",
            ["ja", "nein"]
        )

    # US4: Zusätzliches Reisebudget
    Reisebudget = Betrag_eingeben(
        "\nZusätzliches Jahresbudget in CHF (Enter = 0): ",
        Leer_erlaubt=True
    )

    # Strecken anzeigen
    Strecken_anzeigen(Strecken)

    # Gesamtkosten berechnen
    Gesamtkosten = Gesamtkosten_berechnen(
        Strecken, Reisebudget
    )

    print("\nZusätzliches Reisebudget: CHF", round(Reisebudget, 2))
    print("Gesamtkosten pro Jahr: CHF", round(Gesamtkosten, 2))


# Programm starten
if __name__ == "__main__":
    Hauptprogramm()
