# ------------------------------------------
# Wiederverwendbare Funktionen
# ------------------------------------------

def Ganze_Zahl_eingeben(Frage, Null_erlaubt=False):

    while True:
        Eingabe = input(Frage).strip()

        if Eingabe == "":
            print("Du hast keine Zahl eingegeben.")
            print("Bitte wiederhole deine Eingabe.")

        elif "." in Eingabe or "," in Eingabe:
            print("Bitte verwende nur ganze Zahlen, keine Dezimalzahlen.")

        else:
            try:
                Zahl = int(Eingabe)

                if Zahl < 0:
                    print("Bitte gib keine negative Zahl ein.")

                elif Zahl == 0 and not Null_erlaubt:
                    print("Bitte gib eine Zahl grösser als 0 ein.")

                else:
                    return Zahl

            except ValueError:
                print("Ungültige Eingabe. Bitte verwende nur ganze Zahlen.")


def Betrag_eingeben(Frage, Leer_erlaubt=False):

    while True:
        Eingabe = input(Frage).strip()

        if Eingabe == "":

            if Leer_erlaubt:
                return 0

            else:
                print("Du hast keinen Betrag eingegeben.")
                print("Bitte wiederhole deine Eingabe.")
                continue

        try:
            Betrag = float(Eingabe.replace(",", "."))

            if 0 <= Betrag < float("inf"):
                return Betrag

            else:
                print("Bitte gib einen gültigen, nicht negativen Betrag ein.")

        except ValueError:
            print("Ungültige Eingabe. Bitte gib einen gültigen Betrag ein.")


def Auswahl_eingeben(Frage, Optionen):

    while True:
        Eingabe = input(Frage).lower().strip()

        if Eingabe in Optionen:
            return Eingabe

        elif Eingabe == "":
            print("Du hast keine Auswahl getroffen.")
            print("Bitte wiederhole deine Eingabe.")

        else:
            print("Diese Auswahl ist ungültig.")
            print("Verfügbare Optionen:", ", ".join(Optionen))


# ------------------------------------------
# Nutzungsdauer eingeben
# ------------------------------------------

def Monate_eingeben():

    while True:
        Eingabe = input("Anzahl Monate (0-12): ").strip()

        # Keine Eingabe
        if Eingabe == "":
            print("Du hast keine Zahl eingegeben.")
            print("Bitte gib eine Zahl zwischen 0 und 12 ein.")

        # Dezimalzahlen
        elif "." in Eingabe or "," in Eingabe:
            print("Bitte verwende nur ganze Zahlen, keine Dezimalzahlen.")

        else:
            try:
                Monate = int(Eingabe)

                # Gültige Eingabe
                if 0 <= Monate <= 12:
                    return Monate

                # Negative Zahl
                elif Monate < 0:
                    print("Die Anzahl Monate darf nicht negativ sein.")

                # Mehr als 12 Monate
                else:
                    print("Ein Jahr hat maximal 12 Monate.")
                    print("Bitte gib eine Zahl zwischen 0 und 12 ein.")

            except ValueError:
                print("Ungültige Eingabe.")
                print("Bitte verwende nur ganze Zahlen.")


# ------------------------------------------
# Berechnungsfunktionen
# ------------------------------------------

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

    print("\n" + "=" * 52)
    print("                STRECKE ERFASSEN")
    print("=" * 52)

    print("\nErfasse deine gewünschte Verbindung.")

    # US1: Startpunkt
    while True:

        Startpunkt = input("\nStartpunkt: ").strip()

        if Startpunkt == "":
            print("Bitte gib einen Startpunkt ein.")

        else:
            break

    # US1: Zielpunkt
    while True:

        Zielpunkt = input("Zielpunkt: ").strip()

        if Zielpunkt == "":
            print("Bitte gib einen Zielpunkt ein.")

        elif Zielpunkt.lower() == Startpunkt.lower():
            print("Start- und Zielpunkt dürfen nicht identisch sein.")

        else:
            break

    # US3: Wöchentliche Fahrhäufigkeit
    print("\nWie oft fährst du diese Strecke pro Woche?")
    print("Eine Hin- und Rückfahrt zählt als eine Fahrt.")
    print("Falls du nicht regelmässig pro Woche fährst, gib 0 ein.")

    Haeufigkeit = Ganze_Zahl_eingeben(
        "Anzahl Fahrten pro Woche: ",
        Null_erlaubt=True
    )

    # US3: Monatliche Fahrhäufigkeit
    if Haeufigkeit == 0:

        print("\nWie oft fährst du diese Strecke pro Monat?")

        Haeufigkeit = Ganze_Zahl_eingeben(
            "Anzahl Fahrten pro Monat: "
        )

        Zeitraum = "m"

    else:
        Zeitraum = "w"

    # US3: Nutzungsdauer
    print("\nWährend wie vielen Monaten pro Jahr")
    print("nutzt du diese Verbindung?")

    Monate = Monate_eingeben()

    # US3: Ticketpreis
    print("\nWie viel kostet eine Hin- und Rückfahrt?")
    print("Bitte gib den Normalpreis ohne Halbtax")
    print("oder andere Abonnemente ein.")

    Normalpreis = Betrag_eingeben(
        "Ticketpreis in CHF: "
    )

    # Anzahl Fahrten berechnen
    Anzahl_Fahrten = Anzahl_Fahrten_berechnen(
        Haeufigkeit,
        Zeitraum,
        Monate
    )

    # Fahrtkosten berechnen
    Kosten = Fahrtkosten_berechnen(
        Anzahl_Fahrten,
        Normalpreis
    )

    # Zeitraum für die Ausgabe
    if Zeitraum == "w":
        Zeitraum_Text = "Woche"

    else:
        Zeitraum_Text = "Monat"

    # Bestätigung und Zusammenfassung
    print("\n" + "=" * 52)
    print("         STRECKE ERFOLGREICH ERFASST")
    print("=" * 52)

    print(f"\nStartpunkt:       {Startpunkt}")
    print(f"Zielpunkt:        {Zielpunkt}")
    print(f"Fahrhäufigkeit:   {Haeufigkeit} pro {Zeitraum_Text}")
    print(f"Nutzungsdauer:    {Monate} Monate")
    print(f"Ticketpreis:      CHF {Normalpreis:.2f}")
    print(f"Anzahl Fahrten:   ca. {Anzahl_Fahrten:.1f}")
    print(f"Gesamtkosten:     CHF {Kosten:.2f}")

    print("\nDie Gesamtkosten entsprechen dem Normalpreis")
    print("ohne Halbtax oder andere Abonnemente.")

    print("=" * 52)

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

    print("\n" + "=" * 52)
    print("                STRECKENÜBERSICHT")
    print("=" * 52)

    # Überprüfen, ob Strecken vorhanden sind
    if not Strecken:

        print("\nDu hast noch keine Strecken erfasst.")
        print("Füge zuerst eine neue Strecke hinzu.")

        return

    # Gespeicherte Strecken anzeigen
    for Nummer, Strecke in enumerate(Strecken, 1):

        print(f"\n[{Nummer}] {Strecke[0]} - {Strecke[1]}")
        print("-" * 52)

        if Strecke[3] == "w":
            Zeitraum = "Woche"

        else:
            Zeitraum = "Monat"

        print(f"Fahrhäufigkeit:   {Strecke[2]} pro {Zeitraum}")
        print(f"Nutzungsdauer:    {Strecke[4]} Monate")
        print(f"Ticketpreis:      CHF {Strecke[5]:.2f}")
        print(f"Gesamtkosten:     CHF {Strecke[6]:.2f}")

    print("\n" + "=" * 52)
    print(f"Anzahl erfasster Strecken: {len(Strecken)}")
    print("=" * 52)


# ------------------------------------------
# Gesamtkosten berechnen
# ------------------------------------------

def Gesamtkosten_berechnen(Strecken, Reisebudget):

    Gesamtkosten = 0

    for Strecke in Strecken:

        Gesamtkosten = Gesamtkosten + Strecke[6]

    Gesamtkosten = Gesamtkosten + Reisebudget

    return Gesamtkosten
