# ------------------------------------------
# Installationsabfrage
# ------------------------------------------

def Installation_pruefen():
    print("\n" + "=" * 52)
    print("              PROGRAMMVORBEREITUNG")
    print("=" * 52)

    print("\nFür die Erstellung von PDF-Dokumenten benötigt")
    print("der Pendelrechner zusätzliche Python-Bibliotheken.")

    while True:
        Auswahl = input(
            "\nHast du die requirements.txt bereits installiert?"
            "\n[ja/nein]: "
        ).lower().strip()

        if Auswahl == "ja":
            print("\nDer Pendelrechner wird gestartet.")
            return True

        elif Auswahl == "nein":
            print("\nBitte führe folgenden Befehl im Terminal aus:")
            print("\n    pip install -r requirements.txt")
            print("\nStarte danach den Pendelrechner erneut.")
            return False

        else:
            print("\nUngültige Eingabe.")
            print("Bitte antworte mit ja oder nein.")


# ------------------------------------------
# Hauptmenü
# ------------------------------------------

def Hauptmenu():
    while True:
        print(r"""
+==================================================+
|                                                  |
|                  PENDELRECHNER                   |
|                                                  |
|                 <+> SBB CFF FFS                  |
|                                                  |
|         FHNW - Grundlagen Programmieren          |
+==================================================+
|                                                  |
|        _________________________________         |
|    ___|  [ ]  [ ]  [ ]  [ ]  [ ]  [ ]  |         |
|   /____________________________________|         |
|      O---O                      O---O            |
|  ==============================================  |
+==================================================+

Willkommen zum Pendelrechner!

Der Pendelrechner hilft dir dabei, das günstigste
ÖV-Angebot für dein individuelles Reiseverhalten
in der Schweiz zu finden.

Basierend auf deinen Strecken und deiner
Fahrhäufigkeit vergleicht das Programm:

    - Einzelfahrten ohne Abonnement
    - Halbtax
    - Halbtax PLUS
    - Streckenabonnement
    - Generalabonnement (GA)

Hinweis:
Spezielle Abonnementvarianten werden bei der
Berechnung nicht berücksichtigt.

+==================================================+
|                    HAUPTMENÜ                     |
+==================================================+

    [1] Beliebte Strecken auswählen
    [2] Eigene Strecke hinzufügen
    [3] Gespeicherte Strecken anzeigen
    [4] Gespeicherte Strecke löschen

    [0] Programm beenden

+==================================================+
""")

        Auswahl = input("Deine Auswahl: ").strip()

        # Beliebte Strecken auswählen
        if Auswahl == "1":
            Beliebte_Strecken()

        # Eigene Strecke hinzufügen
        elif Auswahl == "2":
            Strecke_hinzufuegen()

        # Gespeicherte Strecken anzeigen
        elif Auswahl == "3":
            Strecken_anzeigen()

        # Gespeicherte Strecke löschen
        elif Auswahl == "4":
            Strecke_loeschen()

        # Programm beenden
        elif Auswahl == "0":
            print("\n" + "=" * 52)
            print("Vielen Dank für die Nutzung des Pendelrechners!")
            print("Wir wünschen dir eine gute Fahrt.")
            print("=" * 52)
            break

        # Ungültige Eingabe
        else:
            print("\nDiese Auswahl ist ungültig.")
            print("Bitte wähle eine Zahl von 0 bis 4.")
            continue

        input(
            "\nDrücke Enter, um zum Hauptmenü zurückzukehren."
        )


# ------------------------------------------
# Programmstart
# ------------------------------------------

if __name__ == "__main__":
    if Installation_pruefen():
        Hauptmenu()# Pendlerrechner - Startpunkt der App
# startet alle User Stories in der richtigen Reihenfolge

from Strecke_Preis_Budget_Funktionen import Auswahl_eingeben
from alter_vergleich_begruendung import (
    erfasse_profil,
    berechne_optionen,
    zeige_vergleich,
    zeige_hinweis_nachladen,
    zeige_begründung,
)
from uebersicht_pdf_speichern import (
    erfasse_strecken_und_budget,
    zeige_uebersicht,
    erstelle_auswertung,
    speichere_pdf,
    lade_daten,
    speichere_daten,
    strecken_bearbeiten,
)


# US9 + US1, US3, US4: gespeicherte Daten laden oder neu erfassen
def strecken_holen():
    daten = lade_daten()

    if daten is not None:
        antwort = Auswahl_eingeben(
            "Gespeicherte Daten gefunden. Laden? (ja/nein): ",
            ["ja", "nein"]
        )
        if antwort == "ja":
            strecken = strecken_bearbeiten(daten["strecken"])
            return strecken, daten["reisebudget"]

    return erfasse_strecken_und_budget()


def main():
    print("Willkommen beim Pendlerrechner\n")

    strecken, reisebudget = strecken_holen()             # US9, US1, US3, US4
    profil = erfasse_profil()                            # US2

    summe, gesamtkosten = zeige_uebersicht(strecken, reisebudget)   # US5

    optionen = berechne_optionen(gesamtkosten, profil["preise"])    # US6
    zeige_vergleich(optionen, gesamtkosten)
    zeige_hinweis_nachladen(optionen)
    zeige_begründung(optionen)                           # US7

    antwort = Auswahl_eingeben("\nAuswertung als PDF speichern? (ja/nein): ",
                               ["ja", "nein"])
    if antwort == "ja":                                  # US8
        zeilen = erstelle_auswertung(profil, strecken, reisebudget, optionen)
        speichere_pdf(zeilen)

    speichere_daten(profil["gruppe"], strecken, reisebudget)        # US9


if __name__ == "__main__":
    main()

