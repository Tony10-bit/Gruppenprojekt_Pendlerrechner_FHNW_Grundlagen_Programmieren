# Pendlerrechner - Startpunkt der App
# startet alle User Stories in der richtigen Reihenfolge

# ------------------------------------------
# Imports
# ------------------------------------------

from Strecke_Preis_Budget_Funktionen import Auswahl_eingeben, Betrag_eingeben
from altersgruppe_vergleich_begründung import (
    erfasse_profil,
    berechne_optionen,
    zeige_vergleich,
    zeige_hinweis_nachladen,
    zeige_begründung,
    zeige_infos,
)
from übersicht_pdf_speichern import (
    erfasse_strecken_und_budget,
    zeige_uebersicht,
    erstelle_auswertung,
    speichere_pdf,
    lade_daten,
    speichere_daten,
    schreibe_daten,
    loesche_daten,
    lade_geburtsdatum,
    datum_zu_text,
    strecken_bearbeiten,
    waehle_beliebte_strecke,
    beliebte_strecke_umwandeln,
)


# ------------------------------------------
# Installationsabfrage
# ------------------------------------------

def Installation_pruefen():
    print("\n" + "=" * 52)
    print("              PROGRAMMVORBEREITUNG")
    print("=" * 52)

    print("\nFür die Erstellung von PDF-Dokumenten benötigt")
    print("der Pendlerrechner zusätzliche Python-Bibliotheken.")

    while True:
        Auswahl = input(
            "\nHast du die requirements.txt bereits installiert?"
            "\n[ja/nein]: "
        ).lower().strip()

        if Auswahl == "ja":
            print("\nDer Pendlerrechner wird gestartet.")
            return True

        elif Auswahl == "nein":
            print("\nBitte führe folgenden Befehl im Terminal aus:")
            print("\n    py -m pip install -r requirements.txt")
            print("\nStarte danach den Pendlerrechner erneut.")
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
|                  Pendlerrechner                  |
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

Willkommen zum Pendlerrechner!

Der Pendlerrechner hilft dir dabei, das günstigste
ÖV-Angebot für dein individuelles Reiseverhalten
in der Schweiz zu finden.

Basierend auf deinen Strecken und deiner
Fahrhäufigkeit vergleicht das Programm:

    - Einzelfahrten ohne Abonnement
    - Halbtax
    - Halbtax PLUS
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
            print("Vielen Dank für die Nutzung des Pendlerrechners!")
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
# Berechnung (US5 bis US9)
# ------------------------------------------

# US2: Profil abfragen, gespeichertes Geburtsdatum nur bestätigen lassen
def profil_holen():
    geburtsdatum = lade_geburtsdatum()

    if geburtsdatum is not None:
        antwort = Auswahl_eingeben(
            f"\nGespeichertes Geburtsdatum: {datum_zu_text(geburtsdatum)}"
            "\nStimmt das? (ja/nein): ",
            ["ja", "nein"]
        )
        if antwort == "nein":
            geburtsdatum = None      # -> wird in erfasse_profil neu gefragt

    return erfasse_profil(geburtsdatum)

# wird von Menüpunkt 1 und 2 verwendet, sobald Profil und Strecken feststehen
def berechnung_durchfuehren(profil, strecken, reisebudget, speichern=True):
    summe, gesamtkosten = zeige_uebersicht(strecken, reisebudget)   # US5

    optionen = berechne_optionen(gesamtkosten, profil["preise"])    # US6
    zeige_vergleich(optionen, gesamtkosten)
    zeige_hinweis_nachladen(optionen)
    zeige_begründung(optionen) # US7
    zeige_infos(profil["preise"], profil["gruppe"]) # US7

    antwort = Auswahl_eingeben("\nAuswertung als PDF speichern? (ja/nein): ",
                               ["ja", "nein"])
    if antwort == "ja":                                  # US8
        zeilen = erstelle_auswertung(profil, strecken, reisebudget, optionen)
        speichere_pdf(zeilen)

     # beliebte Strecken nicht speichern, sonst gehen eigene Strecken verloren
    if speichern:
        speichere_daten(profil["gruppe"], profil["klasse"],
                        profil["geburtsdatum"], strecken, reisebudget)  # US9


# ------------------------------------------
# Menüpunkt 1: Beliebte Strecken
# ------------------------------------------

def Beliebte_Strecken():
    auswahlen = []
    weitere = "ja"

    while weitere == "ja":
        auswahl = waehle_beliebte_strecke()

        # Benutzer hat 0 = zurück gewählt oder Datei fehlt
        if auswahl is None:
            break

        auswahlen.append(auswahl)
        weitere = Auswahl_eingeben(
            "\nWeitere beliebte Strecke hinzufügen? (ja/nein): ",
            ["ja", "nein"]
        )

    # keine Strecke gewählt -> zurück ins Hauptmenü
    if len(auswahlen) == 0:
        return

    reisebudget = Betrag_eingeben(                       # US4
        "\nZusätzliches Jahresbudget in CHF (Enter = 0): ",
        Leer_erlaubt=True
    )

    profil = profil_holen()                              # US2 (inkl. Klasse)

    # erst jetzt ist die Klasse bekannt -> passenden Preis verwenden
    strecken = []
    for auswahl in auswahlen:
        strecken.append(beliebte_strecke_umwandeln(auswahl, profil["klasse"]))

    berechnung_durchfuehren(profil, strecken, reisebudget, speichern=False)


# ------------------------------------------
# Menüpunkt 2: Eigene Strecke hinzufügen
# ------------------------------------------

# US9 + US1, US3, US4: gespeicherte Daten laden oder neu erfassen
def strecken_holen():
    daten = lade_daten()

    if daten is not None and len(daten["strecken"]) > 0:
        antwort = Auswahl_eingeben(
            "Gespeicherte Daten gefunden. Laden? (ja/nein): ",
            ["ja", "nein"]
        )
        if antwort == "ja":
            strecken = strecken_bearbeiten(daten["strecken"])
            return strecken, daten["reisebudget"]

    return erfasse_strecken_und_budget()


def Strecke_hinzufuegen():
    strecken, reisebudget = strecken_holen()             # US9, US1, US3, US4
    profil = profil_holen()                            # US2
    berechnung_durchfuehren(profil, strecken, reisebudget)


# ------------------------------------------
# Menüpunkt 3: Gespeicherte Strecken anzeigen
# ------------------------------------------

def Strecken_anzeigen():
    daten = lade_daten()

    if daten is None or len(daten["strecken"]) == 0:
        print("\nEs sind noch keine Strecken gespeichert.")
        return

    zeige_uebersicht(daten["strecken"], daten["reisebudget"])


# ------------------------------------------
# Menüpunkt 4: Gespeicherte Strecke löschen
# (nur eigene gespeicherte Strecken, nie die beliebten Strecken)
# ------------------------------------------

def Strecke_loeschen():
    daten = lade_daten()

    if daten is None or len(daten["strecken"]) == 0:
        print("\nEs sind noch keine Strecken gespeichert.")
        return

    strecken = daten["strecken"]

    print("\nGespeicherte Strecken:")
    for nummer, strecke in enumerate(strecken, 1):
        print(f"{nummer}. {strecke[0]} - {strecke[1]}")

    while True:
        eingabe = input("\nWelche Nummer löschen? (0 = zurück): ").strip()

        if eingabe == "0":
            return
        elif eingabe.isdigit() and 1 <= int(eingabe) <= len(strecken):
            break
        else:
            print(f"Bitte eine Zahl von 0 bis {len(strecken)} eingeben.")

    geloescht = strecken.pop(int(eingabe) - 1)
    print(f"Strecke {geloescht[0]} - {geloescht[1]} wurde gelöscht.")

    # letzte Strecke gelöscht -> gespeicherte Daten ganz entfernen
    if len(strecken) == 0:
        loesche_daten()
        print("Es sind keine Strecken mehr gespeichert.")
    else:
        schreibe_daten(daten)


# ------------------------------------------
# Programmstart
# ------------------------------------------

if __name__ == "__main__":
    if Installation_pruefen():
        Hauptmenu()
