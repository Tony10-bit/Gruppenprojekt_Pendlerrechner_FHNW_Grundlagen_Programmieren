# US5 - Übersicht im Terminal

from Strecke_Preis_Budget_Funktionen import (
    Strecke_erfassen,
    Auswahl_eingeben,
    Betrag_eingeben,
    Ganze_Zahl_eingeben,
    Monate_eingeben,
    Anzahl_Fahrten_berechnen,
    Fahrtkosten_berechnen,
)
from preise import PREISSTAND
import os
import json
from datetime import date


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
    zeilen.append(f"Klasse:    {profil['klasse']}. Klasse")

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


# wandelt ein Datum in Text um, z.B. 24.09.2004 (JSON kann kein Datum speichern)
def datum_zu_text(datum):
    return datum.strftime("%d.%m.%Y")


# wandelt Text wie "24.09.2004" wieder in ein Datum um
def text_zu_datum(text):
    teile = text.split(".")
    return date(int(teile[2]), int(teile[1]), int(teile[0]))


# schreibt ein fertiges Daten-Dictionary in die JSON-Datei
def schreibe_daten(daten):
    with open(pfad_daten(), "w", encoding="utf-8") as f:
        json.dump(daten, f, indent=2, ensure_ascii=False)


# US9: speichert Kategorie, Klasse, Geburtsdatum, Strecken und Reisebudget
def speichere_daten(kategorie, klasse, geburtsdatum, strecken, reisebudget):
    daten = {
        "kategorie": kategorie,
        "klasse": klasse,
        "geburtsdatum": datum_zu_text(geburtsdatum),
        "strecken": strecken,
        "reisebudget": reisebudget,
    }

    schreibe_daten(daten)
    print("Ihre Eingaben wurden für das nächste Mal gespeichert.")


# liest das gespeicherte Geburtsdatum, gibt None zurück wenn keines da ist
def lade_geburtsdatum():
    daten = lade_daten()

    if daten is None or "geburtsdatum" not in daten:
        return None

    try:
        return text_zu_datum(daten["geburtsdatum"])
    except ValueError:
        return None
    except IndexError:
        return None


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

# US9: löscht die gespeicherten Daten komplett
def loesche_daten():
    try:
        os.remove(pfad_daten())
    except FileNotFoundError:
        pass   # Datei gibt es schon nicht mehr -> nichts zu tun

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

# ---------- Beliebte Strecken ----------

# Pfad der Datei mit den beliebten Strecken im Projektordner
def pfad_beliebte_strecken():
    projektordner = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(projektordner, "beliebte_strecken.json")


# liest die beliebten Strecken, gibt eine leere Liste zurück bei Problemen
def lade_beliebte_strecken():
    try:
        with open(pfad_beliebte_strecken(), encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        print("Die Datei beliebte_strecken.json wurde nicht gefunden.")
        return []

    except ValueError:
        print("Die Datei beliebte_strecken.json ist beschädigt.")
        return []


# zeigt die beliebten Strecken als Tabelle mit beiden Klassen an
def zeige_beliebte_strecken(beliebte):
    print("\n================== Beliebte Strecken ==================")
    print(f"{'Nr.':<5}{'Von':<14}{'Nach':<14}{'2. Klasse':>11}{'1. Klasse':>11}")
    print("-" * 55)

    for nummer, strecke in enumerate(beliebte, 1):
        preis_2 = f"CHF {strecke['preis_2']:.2f}"
        preis_1 = f"CHF {strecke['preis_1']:.2f}"
        print(f"{nummer:<5}{strecke['start']:<14}{strecke['ziel']:<14}"
              f"{preis_2:>11}{preis_1:>11}")

    print("-" * 55)
    print("Preise = Normalpreis Hin- und Rückfahrt ohne Abo")


# lässt eine beliebte Strecke wählen und fragt Häufigkeit, Zeitraum und Monate ab
# gibt ein neues Dictionary zurück (die Liste der beliebten Strecken bleibt gleich)
# oder None, wenn der Benutzer zurück will
def waehle_beliebte_strecke():
    beliebte = lade_beliebte_strecken()

    if len(beliebte) == 0:
        return None

    zeige_beliebte_strecken(beliebte)

    while True:
        eingabe = input("\nNummer der Strecke wählen (0 = zurück): ").strip()

        if eingabe == "0":
            return None
        elif eingabe.isdigit() and 1 <= int(eingabe) <= len(beliebte):
            break
        else:
            print(f"Bitte eine Zahl von 0 bis {len(beliebte)} eingeben.")

    gewaehlt = beliebte[int(eingabe) - 1]
    print(f"\nGewählt: {gewaehlt['start']} - {gewaehlt['ziel']}")

        # gleiche Fragen wie bei "Eigene Strecke hinzufügen"
    print("\nWie oft fährst du diese Strecke pro Woche?")
    print("Eine Hin- und Rückfahrt zählt als eine Fahrt.")
    print("Falls du nicht regelmässig pro Woche fährst, gib 0 ein.")

    haeufigkeit = Ganze_Zahl_eingeben(
        "Anzahl Fahrten pro Woche: ",
        Null_erlaubt=True
    )

    if haeufigkeit == 0:
        print("\nWie oft fährst du diese Strecke pro Monat?")
        haeufigkeit = Ganze_Zahl_eingeben(
            "Anzahl Fahrten pro Monat: "
        )
        zeitraum = "m"
    else:
        zeitraum = "w"

    print("\nWährend wie vielen Monaten pro Jahr")
    print("nutzt du diese Verbindung?")
    monate = Monate_eingeben()

    auswahl = {
        "start": gewaehlt["start"],
        "ziel": gewaehlt["ziel"],
        "preis_1": gewaehlt["preis_1"],
        "preis_2": gewaehlt["preis_2"],
        "haeufigkeit": haeufigkeit,
        "zeitraum": zeitraum,
        "monate": monate,
    }
    return auswahl


# macht aus einer Auswahl eine normale Strecke mit dem Preis der gewählten Klasse
# Format wie bei Strecke_erfassen(): [Start, Ziel, Häufigkeit, Zeitraum,
#                                     Monate, Normalpreis, Kosten]
def beliebte_strecke_umwandeln(auswahl, klasse):
    if klasse == 1:
        preis = auswahl["preis_1"]
    else:
        preis = auswahl["preis_2"]

    anzahl_fahrten = Anzahl_Fahrten_berechnen(
        auswahl["haeufigkeit"], auswahl["zeitraum"], auswahl["monate"]
    )
    kosten = Fahrtkosten_berechnen(anzahl_fahrten, preis)

    return [auswahl["start"], auswahl["ziel"], auswahl["haeufigkeit"],
            auswahl["zeitraum"], auswahl["monate"], preis, kosten]