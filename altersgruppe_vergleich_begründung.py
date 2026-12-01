# US2, US6, US7 - Altersgruppe + Klasse, Vergleich günstigste Option, Begründung

from preise import PREISE, PREISSTAND, HALBTAX_FAKTOR  
from datetime import date

# ---------- US2: Altersgruppe eingeben ---------- 

# Altersgrenzen (bis und mit diesem Alter)
ALTER_GRATIS_BIS = 5
ALTER_KIND_BIS = 15
ALTER_JUGEND_BIS = 24
ALTER_GA_25 = 25
ALTER_ERWACHSENE_BIS = 64
ALTER_MAX = 120

# fragt das Geburtsdatum ab (TT.MM.JJJJ), bis es gueltig ist

def frage_geburtsdatum():
    while True:
        eingabe = input("Bitte Geburtsdatum eingeben:(TT.MM.JJJJ): ").strip()
        teile = eingabe.split(".")

        if len(teile) != 3:
            print("Bitte im Format TT.MM.JJJJ eingeben, z.B. 15.03.1998.")
            continue

        try:
            tag = int(teile[0])
            monat = int(teile[1])
            jahr = int(teile[2])
            geburtsdatum = date(jahr, monat, tag)
        except ValueError:
            print("Dieses Datum gibt es nicht. Bitte nochmals eingeben.")
            continue

        alter = berechne_alter(geburtsdatum, date.today())

        if geburtsdatum > date.today():
            print("Das Geburtsdatum darf nicht in der Zukunft liegen.")
        elif alter > ALTER_MAX:
            print(f"Das Alter darf hoechstens {ALTER_MAX} Jahre sein.")
        else:
            return geburtsdatum

# berechnet das Alter an einem bestimmten Tag 
def berechne_alter(geburtsdatum, heute):
    alter = heute.year - geburtsdatum.year

    # Geburtstag ist dieses Jahr noch nicht gewesen -> ein Jahr weniger
    if heute.month < geburtsdatum.month:
        alter = alter - 1
    elif heute.month == geburtsdatum.month and heute.day < geburtsdatum.day:
        alter = alter - 1

    return alter

# fragt nach der Klasse, gibt 1 oder 2 zurueck

def frage_klasse():
    while True:
        antwort = input("In welcher Klasse reisen Sie? (1/2): ").strip()

        if antwort == "1" or antwort == "2":
            return int(antwort)
        else:
            print("Bitte 1 oder 2 eingeben.")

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
    elif alter == ALTER_GA_25:
        return "25 Jahre"
    elif alter <= ALTER_ERWACHSENE_BIS:
        return "Erwachsene"
    else:
        return "Senior"

# US2: Errechnet Alter und Halbtax ab und gibt das Profil zurück

def erfasse_profil():
    geburtsdatum = frage_geburtsdatum()
    alter = berechne_alter(geburtsdatum, date.today())
    gruppe = bestimme_altersgruppe(alter)
    hat_halbtax = frage_halbtax()
    klasse = frage_klasse()

    # wer schon ein Halbtax hat, muss es nicht nochmals bezahlen
    if hat_halbtax:
        halbtax_preis = 0
    else:
        halbtax_preis = PREISE[gruppe]["halbtax"]

    preise = {
        "halbtax": halbtax_preis,
        "plus": PREISE[gruppe]["plus"],
        "ga": PREISE[gruppe]["ga"][klasse],
    }

    print(f"\nAlter: {alter} Jahre")
    print(f"Altersgruppe: {gruppe}, {klasse}. Klasse")
    if alter <= ALTER_GRATIS_BIS:
        print("Hinweis: Kinder unter 6 Jahren reisen in Begleitung gratis.")
    print(f"Preise (Stand {PREISSTAND}): Halbtax CHF {halbtax_preis}, "
          f"GA CHF {preise['ga']}")

    profil = {"alter": alter, "gruppe": gruppe, "klasse": klasse,
              "preise": preise}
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
