# US2, US6, US7 - Altersgruppe + Klasse, Vergleich günstigste Option,
# Begründung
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


# fragt das Geburtsdatum ab (TT.MM.JJJJ), bis es gültig ist

def frage_geburtsdatum():
    while True:
        eingabe = input("Bitte Geburtsdatum eingeben (TT.MM.JJJJ): ").strip()
        teile = eingabe.split(".")

        if len(teile) != 3 or len(teile[2]) != 4:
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
            print(f"Das Alter darf höchstens {ALTER_MAX} Jahre sein.")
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
# ist das Geburtsdatum schon bekannt, wird es nicht nochmals gefragt
def erfasse_profil(geburtsdatum=None):
    if geburtsdatum is None:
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

    profil = {"geburtsdatum": geburtsdatum, "alter": alter, "gruppe": gruppe,
              "klasse": klasse, "preise": preise}
    return profil


# ---------- US6: Vergleich günstigste Option ----------

# Kosten mit Halbtax PLUS, gerechnet mit ganzen Paketen:
# ist das Guthaben aufgebraucht, muss man selbst ein neues Paket kaufen
# nicht gebrauchtes eigenes Geld kommt zurück, der Bonus verfällt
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


# US6: zeigt alle Optionen als Ranking und markiert die günstigste
def zeige_vergleich(optionen, fahrtkosten):
    beste_kosten = round(optionen[0][0], 2)

    print(f"\nKostenvergleich pro Jahr (Preise Stand {PREISSTAND})")
    print("Die Ersparnis ist im Vergleich zu Einzelbilletten ohne Abo.")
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
            text = text + f"  ({pakete} Pakete nötig)" 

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


# US7: erklärt, wie eindeutig die Empfehlung ist

def zeige_begründung(optionen):
    beste_kosten, beste_name, beste_pakete = optionen[0]
    zweite_kosten, zweite_name, zweite_pakete = optionen[1]
    differenz = zweite_kosten - beste_kosten

    print("\nBegründung der Empfehlung")
    print(f"Beste Option:      {beste_name} (CHF {beste_kosten:.2f})")
    print(f"Zweitbeste Option: {zweite_name} (CHF {zweite_kosten:.2f})")
    print(f"Differenz:         CHF {differenz:.2f} pro Jahr")

    if round(differenz, 2) == 0:
        print(f"{beste_name} und {zweite_name} kosten gleich viel.")
    else:
        print(f"{beste_name} ist CHF {differenz:.2f} pro Jahr günstiger "
              f"als {zweite_name}.")

    # bei kleinem Unterschied: Tipp, welche Option flexibler ist
    if differenz < GRENZE_FAST_GLEICH:
        print("Der Unterschied ist klein. Tipp:")
        if beste_name == "GA" or zweite_name == "GA":
            print("Mit dem GA fahren Sie unbegrenzt. Wenn Sie öfter fahren "
                    "als geplant, lohnt sich das GA.")
        elif "PLUS" in beste_name or "PLUS" in zweite_name:
            print("Bei Halbtax PLUS bezahlen Sie das Guthaben im Voraus. "
                    "Fahren Sie weniger als geplant, verfällt der Bonus.")
            print("Das kleinere Paket oder Halbtax allein ist darum "
                    "flexibler.")
        else:
            print("Wenn Sie öfter fahren als geplant, lohnt sich das "
                    "Halbtax.")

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
                      "zurück.")
                print(f"Dann kostet das GA nur CHF {ga_mit_hinterlegung:.2f}"
                      " und ist die günstigste Option.")


# --------- US7 Zusatz: Informationen zu den Optionen ------

def info_einzelbillette():
    print("\nKein Abo (Einzelbillette)")
    print("Sie kaufen jedes Billett zum vollen Preis.")
    print("Das lohnt sich, wenn Sie nur selten mit dem ÖV fahren.")


def info_halbtax(preise):
    print("\nHalbtax")
    if preise["halbtax"] == 0:
        print("Für Sie fallen keine Kosten für das Halbtax an.")
    else:
        print(f"Das Halbtax kostet CHF {preise['halbtax']} pro Jahr.")
    print("Damit bezahlen Sie für fast alle Billette nur den halben Preis.")
    print("Es lohnt sich, sobald Sie mehr als das Doppelte des Abopreises")
    print("für Billette ausgeben würden.")


def info_halbtax_plus(preise):
    print("\nHalbtax PLUS")
    print("Halbtax PLUS ist ein Guthaben, das Sie im Voraus kaufen.")
    print("Sie bezahlen weniger, als Sie an Guthaben erhalten.")
    print("Mit dem Guthaben kaufen Sie Billette zum Halbtax-Preis.")
    print("Halbtax PLUS gibt es nur zusammen mit einem Halbtax.")
    print("\nEin Paket ist ein Guthaben, das Sie auf einmal kaufen:")
    for name, paket in preise["plus"].items():
        paket_preis, guthaben = paket
        bonus = guthaben - paket_preis
        print(f"  {name}: Sie bezahlen CHF {paket_preis} und erhalten "
              f"CHF {guthaben} (CHF {bonus} Bonus)")
    print("Ist das Guthaben aufgebraucht, kaufen Sie selbst ein neues Paket.")
    print("Bleibt Geld übrig, erhalten Sie Ihre eigene Einzahlung zurück,")
    print("der Bonus verfällt.")


def info_ga(preise, gruppe):
    tag_wert = preise["ga"] / TAGE_PRO_JAHR
    gutschrift = tag_wert * GA_HINTERLEGUNG_TAGE
    print("\nGA (Generalabonnement)")
    print(f"Das GA kostet CHF {preise['ga']} pro Jahr.")
    print("Damit fahren Sie ein Jahr lang mit Zug, Bus, Tram und den")
    print("meisten Schiffen in der ganzen Schweiz, ohne Billett.")

    if gruppe == "25 Jahre":
        print("\nGA für 25-Jährige")
        print("Dieses GA gibt es nur, solange Sie 25 Jahre alt sind.")
        print("Nach Ihrem 26. Geburtstag wird es automatisch in ein")
        print("GA Erwachsene umgewandelt und mit der nächsten Rechnung")
        print("teurer verrechnet. Wenn Sie das nicht möchten, müssen Sie")
        print("es rechtzeitig kündigen.")
    elif gruppe == "Jugend":
        print("\nGA Jugend")
        print("Dieses GA gibt es nur bis zum Tag vor Ihrem 25. Geburtstag.")
        print("Danach wird es automatisch in ein GA für 25-Jährige")
        print("umgewandelt und mit der nächsten Rechnung teurer verrechnet.")

    print("\nGA hinterlegen")
    print("Wenn Sie das GA eine Zeit lang nicht brauchen, z.B. in den")
    print("Ferien, können Sie es hinterlegen. Das ist gratis.")
    print(f"Pro Abojahr sind höchstens {GA_HINTERLEGUNG_TAGE} Tage möglich.")
    print("Für jeden hinterlegten Tag erhalten Sie einen Teil des")
    print("Jahrespreises zurück: GA-Preis x Tage / 365.")
    print(f"Ein Tag bringt Ihnen CHF {tag_wert:.2f}, "
          f"{GA_HINTERLEGUNG_TAGE} Tage bringen CHF {gutschrift:.2f}.")
    print(f"Mit {GA_HINTERLEGUNG_TAGE} Tagen Hinterlegung kostet das GA "
          f"noch CHF {preise['ga'] - gutschrift:.2f}.")


# fragt, zu welcher Option man mehr wissen möchte, bis 0 gewählt wird
def zeige_infos(preise, gruppe):
    while True:
        print("\nMöchten Sie mehr Informationen zu einer Option?")
        print("1 = GA")
        print("2 = Halbtax")
        print("3 = Halbtax PLUS")
        print("4 = Kein Abo (Einzelbillette)")
        print("0 = Weiter")
        auswahl = input("Auswahl: ").strip()

        if auswahl == "1":
            info_ga(preise, gruppe)
        elif auswahl == "2":
            info_halbtax(preise)
        elif auswahl == "3":
            info_halbtax_plus(preise)
        elif auswahl == "4":
            info_einzelbillette()
        elif auswahl == "0":
            break
        else:
            print("Bitte 0, 1, 2, 3 oder 4 eingeben.")

