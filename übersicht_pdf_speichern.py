# US5 - Übersicht im Terminal

from Strecke_Preis_Budget_Funktionen import (
    Strecke_erfassen,
    Auswahl_eingeben,
    Betrag_eingeben,
    Ganze_Zahl_eingeben,
)
from preise import PREISSTAND
import os
import json
from datetime import date

# die Preise in preise.py gelten nur für die 2. Klasse
KLASSE = "2. Klasse"


# Betrag schön formatieren
def formatiere_betrag(betrag):
    return "CHF " + f"{betrag:,.0f}".replace(",", "'")


# fragt alle Strecken und das Reisebudget ab (US1, US3, US4)
def erfasse_strecken_und_budget():
    strecken = []
    weitere_strecke = "ja"

    while weitere_strecke == "ja":
        strecke = Strecke_erfassen()
        strecken.append(strecke)

        weitere_strecke = Auswahl_eingeben(
            "\nWeitere Strecke hinzufügen? (ja/nein): ",
            ["ja", "nein"]
        )

    reisebudget = Betrag_eingeben(
        "\nZusätzliches Jahresbudget in CHF (Enter = 0): ",
        Leer_erlaubt=True
    )

    return strecken, reisebudget


# US5: zeigt die Übersicht im Terminal an
def zeige_uebersicht(strecken, reisebudget):
    print("\n========== Übersicht ==========")

    summe_strecken = 0

    for nummer, strecke in enumerate(strecken, 1):
        start, ziel, haeufigkeit, zeitraum, monate, normalpreis, kosten = strecke

        if zeitraum == "w":
            zeitraum_text = "pro Woche"
        else:
            zeitraum_text = "pro Monat"

        print(f"\nRoute {nummer}")
        print(f"Von:         {start}")
        print(f"Nach:        {ziel}")
        print(f"Häufigkeit:  {haeufigkeit}x {zeitraum_text}")
        print(f"Monate:      {monate}")
        print(f"Normalpreis: CHF {normalpreis:.2f}")
        print(f"Kosten:      {formatiere_betrag(kosten)}")

        summe_strecken = summe_strecken + kosten

    gesamtkosten = summe_strecken + reisebudget

    print("\n-------------------------------")
    print(f"Fahrtkosten Strecken:   {formatiere_betrag(summe_strecken)}")
    print(f"Reisebudget:            {formatiere_betrag(reisebudget)}")
    print(f"Gesamtkosten pro Jahr:  {formatiere_betrag(gesamtkosten)}")
    print("===============================")

    return summe_strecken, gesamtkosten

# ---------- US8: Auswertung ----------

# erstellt die Auswertung als Liste von Textzeilen
# dieselben Zeilen werden zuerst im Terminal und später im PDF verwendet
def erstelle_auswertung(profil, strecken, reisebudget, optionen):
    zeilen = []

    zeilen.append("Auswertung Pendlerrechner")
    zeilen.append("=" * 50)
    zeilen.append(f"Kategorie: {profil['gruppe']} ({profil['alter']} Jahre)")
    zeilen.append(f"Klasse:    {KLASSE}")

    # Strecken
    zeilen.append("")
    zeilen.append("Strecken")
    zeilen.append("-" * 50)

    summe_strecken = 0

    for nummer, strecke in enumerate(strecken, 1):
        start, ziel, haeufigkeit, zeitraum, monate, normalpreis, kosten = strecke

        if zeitraum == "w":
            zeitraum_text = "pro Woche"
        else:
            zeitraum_text = "pro Monat"

        zeilen.append(f"{nummer}. {start} - {ziel}: {haeufigkeit}x {zeitraum_text}, "
                      f"{monate} Monate, {formatiere_betrag(kosten)}")

        summe_strecken = summe_strecken + kosten

    gesamtkosten = summe_strecken + reisebudget

    zeilen.append("")
    zeilen.append(f"Fahrtkosten Strecken:  {formatiere_betrag(summe_strecken)}")
    zeilen.append(f"Reisebudget:           {formatiere_betrag(reisebudget)}")
    zeilen.append(f"Total ohne Abo:        {formatiere_betrag(gesamtkosten)}")

    # Kostenvergleich (optionen ist schon nach Kosten sortiert)
    zeilen.append("")
    zeilen.append("Kostenvergleich pro Jahr")
    zeilen.append("-" * 50)

    rang = 1
    for kosten, name, pakete in optionen:
        text = f"{rang}. {name:<20} {formatiere_betrag(kosten):>12}"

        if pakete > 1:
            text = text + f"  ({pakete} Pakete)"

        zeilen.append(text)
        rang = rang + 1

    # beste Option
    beste_kosten, beste_name, beste_pakete = optionen[0]
    ersparnis = gesamtkosten - beste_kosten

    zeilen.append("")
    zeilen.append(f"Beste Option: {beste_name} für {formatiere_betrag(beste_kosten)}")
    zeilen.append(f"Ersparnis gegenüber ohne Abo: {formatiere_betrag(ersparnis)}")

    # Hinweis Preisstand
    zeilen.append("")
    zeilen.append(f"Preise: Stand {PREISSTAND}, Quelle www.sbb.ch.")
    zeilen.append("Alle Angaben ohne Gewähr.")

    return zeilen

# US8: speichert die Auswertung als PDF (braucht: python -m pip install fpdf2)
# gibt den Speicherort zurück, oder None wenn es nicht geklappt hat
def speichere_pdf(zeilen):
    try:
        from fpdf import FPDF
    except ImportError:
        print("PDF nicht möglich: Bitte zuerst 'python -m pip install fpdf2' ausführen.")
        return None

        # Ordner "auswertung" im Projektordner (gleicher Ordner wie diese Datei)
    projektordner = os.path.dirname(os.path.abspath(__file__))
    ordner = os.path.join(projektordner, "Auswertung")

    # Ordner erstellen, falls er noch nicht existiert
    os.makedirs(ordner, exist_ok=True)

    # Dateiname mit Datum, z.B. auswertung/auswertung_2026-11-30.pdf
    dateiname = f"auswertung_{date.today()}.pdf"
    pfad = os.path.join(ordner, dateiname)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Courier", size=10)   # Courier: alle Zeichen gleich breit

    for zeile in zeilen:
        # Standardschrift kann ä, ö, ü; unbekannte Zeichen werden zu ?
        text = zeile.encode("latin-1", "replace").decode("latin-1")
        pdf.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")

    try:
        pdf.output(pfad)
    except PermissionError:
        print("PDF konnte nicht gespeichert werden. "
              "Ist die Datei noch in einem anderen Programm geöffnet?")
        return None

    print(f"Die Auswertung wurde gespeichert unter:\n{pfad}")
    return pfad
# ---------- US9: Daten speichern und laden ----------

# Pfad der JSON-Datei im Projektordner
def pfad_daten():
    projektordner = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(projektordner, "gespeicherte_daten.json")


# US9: speichert Kategorie, Klasse, Strecken und Reisebudget
def speichere_daten(kategorie, strecken, reisebudget):
    daten = {
        "kategorie": kategorie,
        "klasse": KLASSE,
        "strecken": strecken,
        "reisebudget": reisebudget,
    }

    with open(pfad_daten(), "w", encoding="utf-8") as f:
        json.dump(daten, f, indent=2, ensure_ascii=False)

    print("Ihre Eingaben wurden für das nächste Mal gespeichert.")


# US9: lädt die gespeicherten Daten
# gibt None zurück, wenn keine (gültige) Datei vorhanden ist
def lade_daten():
    try:
        with open(pfad_daten(), encoding="utf-8") as f:
            daten = json.load(f)
        return daten

    except FileNotFoundError:
        return None

    except ValueError:
        print("Die gespeicherte Datei ist beschädigt und wird ignoriert.")
        return None


# US9: geladene Strecken anzeigen, ergänzen oder löschen
def strecken_bearbeiten(strecken):
    while True:
        print("\nGespeicherte Strecken:")
        for nummer, strecke in enumerate(strecken, 1):
            print(f"{nummer}. {strecke[0]} - {strecke[1]}")

        auswahl = Auswahl_eingeben(
            "\nStrecke (h)inzufügen, (l)öschen oder (f)ertig? ",
            ["h", "l", "f"]
        )

        if auswahl == "h":
            strecken.append(Strecke_erfassen())

        elif auswahl == "l":
            nummer = Ganze_Zahl_eingeben("Welche Nummer löschen? ")
            if nummer <= len(strecken):
                geloescht = strecken.pop(nummer - 1)
                print(f"Strecke {geloescht[0]} - {geloescht[1]} gelöscht.")
            else:
                print("Diese Nummer gibt es nicht.")

        else:
            if len(strecken) == 0:
                print("Bitte mindestens eine Strecke erfassen.")
            else:
                return strecken