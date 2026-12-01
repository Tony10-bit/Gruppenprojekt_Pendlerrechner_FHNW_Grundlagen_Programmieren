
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

        # US3: Ticketpreis (Normalpreis ohne Halbtax oder anderes Abo)
    Normalpreis = Betrag_eingeben(
        "Normalpreis pro Hin- und Rückfahrt in CHF (ohne Halbtax/Abo): "
    )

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

# US2, US6, US7 - Altersgruppe, Vergleich günstigste Option, Begründung

from preise import PREISE, PREISSTAND, HALBTAX_FAKTOR  

# ---------- US2: Altersgruppe eingeben ---------- 

# Altersgrenzen (bis und mit diesem Alter)
ALTER_GRATIS_BIS = 5
ALTER_KIND_BIS = 15
ALTER_JUGEND_BIS = 24
ALTER_ERWACHSENE_BIS = 64
ALTER_MAX = 120

# fragt das Alter ab, bis eine gültige Zahl eingegeben wird
def frage_alter():
    while True:
        eingabe = input("Wie alt sind Sie? ").strip()

        try:
            alter = int(eingabe)
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if alter < 0 or alter > ALTER_MAX:
            print(f"Bitte ein Alter zwischen 0 und {ALTER_MAX} eingeben.")
        else:
            return alter

# fragt, ob man schon ein Halbtax hat (True = ja, False = nein)
def frage_halbtax():
    while True:
        antwort = input("Besitzen Sie bereits ein Halbtax? (ja/nein): ")
        antwort = antwort.strip().lower()

        if antwort == "ja":
            return True
        elif antwort == "nein":
            return False
        else:
            print("Bitte ja oder nein eingeben.")

# ordnet das Alter einer Altersgruppe zu
def bestimme_altersgruppe(alter):
    if alter <= ALTER_KIND_BIS:
        return "Kind"
    elif alter <= ALTER_JUGEND_BIS:
        return "Jugend"
    elif alter <= ALTER_ERWACHSENE_BIS:
        return "Erwachsene"
    else:
        return "Senior"

# US2: fragt Alter und Halbtax ab und gibt das Profil zurueck
def erfasse_profil():
    alter = frage_alter()
    gruppe = bestimme_altersgruppe(alter)
    hat_halbtax = frage_halbtax()

    # wer schon ein Halbtax hat, muss es nicht nochmals bezahlen
    if hat_halbtax:
        halbtax_preis = 0
    else:
        halbtax_preis = PREISE[gruppe]["halbtax"]

    preise = {
        "halbtax": halbtax_preis,
        "plus": PREISE[gruppe]["plus"],
        "ga": PREISE[gruppe]["ga"],
    }

    print(f"\nAltersgruppe: {gruppe}")
    if alter <= ALTER_GRATIS_BIS:
        print("Hinweis: Kinder unter 6 Jahren reisen in Begleitung gratis.")
    print(f"Preise (Stand {PREISSTAND}): Halbtax CHF {halbtax_preis}, "
          f"GA CHF {preise['ga']}")

    profil = {"alter": alter, "gruppe": gruppe, "preise": preise}
    return profil

# ---------- US6: Vergleich günstigste Option ---------- 

# Kosten mit Halbtax PLUS, gerechnet mit ganzen Paketen:
# ist das Guthaben aufgebraucht, muss man selbst ein neues Paket kaufen
# nicht gebrauchtes eigenes Geld kommt zurück, der Bonus verfàllt
# gibt (kosten, anzahl_pakete) zurueck
def kosten_halbtax_plus(fahrtkosten, halbtax_preis, paket_preis, guthaben):
    noch_zu_bezahlen = fahrtkosten * HALBTAX_FAKTOR
    bezahlt = 0
    anzahl_pakete = 0

    while noch_zu_bezahlen > 0:
        anzahl_pakete = anzahl_pakete + 1

        if noch_zu_bezahlen <= paket_preis:
            # Rest der eigenen Einzahlung kommt zurueck
            bezahlt = bezahlt + noch_zu_bezahlen
            noch_zu_bezahlen = 0
        elif noch_zu_bezahlen <= guthaben:
            # Bonus wird gebraucht, man bezahlt das ganze Paket
            bezahlt = bezahlt + paket_preis
            noch_zu_bezahlen = 0
        else:
            # Guthaben reicht nicht, neues Paket kaufen
            bezahlt = bezahlt + paket_preis
            noch_zu_bezahlen = noch_zu_bezahlen - guthaben

    return halbtax_preis + bezahlt, anzahl_pakete


# berechnet alle Optionen und gibt sie sortiert zurueck
# jede Option ist ein Tupel (kosten, name, anzahl_pakete)
def berechne_optionen(fahrtkosten, preise):
    optionen = []
    optionen.append((fahrtkosten, "Kein Abo", 0))

    halbtax = preise["halbtax"] + fahrtkosten * HALBTAX_FAKTOR
    optionen.append((halbtax, "Halbtax", 0))

    for name, paket in preise["plus"].items():
        paket_preis, guthaben = paket
        kosten, pakete = kosten_halbtax_plus(fahrtkosten, preise["halbtax"],
                                             paket_preis, guthaben)
        optionen.append((kosten, "Halbtax " + name, pakete))

    optionen.append((preise["ga"], "GA", 0))

    # Tupel werden nach dem ersten Wert sortiert, also nach den Kosten
    optionen.sort()
    return optionen


    while noch_zu_bezahlen > 0:
        anzahl_pakete = anzahl_pakete + 1

# US6: zeigt alle Optionen als Ranking und markiert die günstigste
def zeige_vergleich(optionen, fahrtkosten):
    beste_kosten = round(optionen[0][0], 2)

    print("\nKostenvergleich pro Jahr")
    print("-" * 70)

    rang = 1
    for kosten, name, pakete in optionen:
        ersparnis = fahrtkosten - kosten
        text = f"{rang}. {name:<20} CHF {kosten:>8.2f}"

        if ersparnis >= 0:
            text = text + f"  spart CHF {ersparnis:.2f}"
        else:
            text = text + f"  CHF {-ersparnis:.2f} teurer"

        if pakete > 1:
            text = text + f"  ({pakete} Pakete)"

        if round(kosten, 2) == beste_kosten:
            text = text + "  <- Beste Option"

        print(text)
        rang = rang + 1

    print("-" * 70)

# Hinweis, wenn die beste Option Halbtax PLUS ist und nachgeladen werden muss
def zeige_hinweis_nachladen(optionen):
    kosten, name, pakete = optionen[0]

    if pakete > 1:
        print(f"Hinweis: Bei {name} reicht ein Guthaben nicht für das "
              f"ganze Jahr. Sie müssen {pakete - 1}x selbst ein neues "
              "Paket kaufen.")
        print("Das GA gilt dagegen das ganze Jahr ohne Nachladen.")

# --------- US 7 Begründung der Empfehlung ------

GRENZE_FAST_GLEICH = 50

# GA hinterlegen (Tarif T654): gratis, maximal 30 Tage pro Abojahr
# Gutschrift = Jahrespreis x hinterlegte Tage / 365
GA_HINTERLEGUNG_TAGE = 30
TAGE_PRO_JAHR = 365


# US7: erklaert, wie eindeutig die Empfehlung ist

def zeige_begründung(optionen):
    beste_kosten, beste_name, beste_pakete = optionen[0]
    zweite_kosten, zweite_name, zweite_pakete = optionen[1]
    differenz = zweite_kosten - beste_kosten

    print("\nBegründung der Empfehlung")
    print(f"Beste Option:      {beste_name} (CHF {beste_kosten:.2f})")
    print(f"Zweitbeste Option: {zweite_name} (CHF {zweite_kosten:.2f})")
    print(f"Differenz:         CHF {differenz:.2f} pro Jahr")

    if differenz < GRENZE_FAST_GLEICH:
        print("Hinweis: Die beiden Optionen sind fast gleich teuer.")

    for kosten, name, pakete in optionen:
        if name == "GA" and name != beste_name:
            mehrkosten = kosten - beste_kosten
            gutschrift = kosten * GA_HINTERLEGUNG_TAGE / TAGE_PRO_JAHR

            # lohnt sich, wenn die Gutschrift die Mehrkosten deckt
            if mehrkosten <= gutschrift:
                ga_mit_hinterlegung = kosten - gutschrift
                print(f"Hinweis: Das GA ist CHF {mehrkosten:.2f} teurer.")
                print(f"Wenn Sie es {GA_HINTERLEGUNG_TAGE} Tage "
                      f"hinterlegen, erhalten Sie CHF {gutschrift:.2f} "
                      "zurueck.")
                print(f"Dann kostet das GA nur CHF {ga_mit_hinterlegung:.2f}.")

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
