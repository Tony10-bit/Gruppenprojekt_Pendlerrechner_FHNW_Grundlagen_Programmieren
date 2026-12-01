# Pendlerrechner - Startpunkt der App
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

