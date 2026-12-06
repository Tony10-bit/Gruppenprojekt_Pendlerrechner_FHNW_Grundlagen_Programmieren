# 🚆 Pendelrechner – Welches ÖV-Abo lohnt sich? (Konsole)
 
Python-Konsolenprogramm, das für das persönliche Reiseverhalten das
günstigste ÖV-Angebot in der Schweiz findet: kein Abo, Halbtax,
Halbtax PLUS oder GA.
Gruppenprojekt im Modul *Grundlagen Programmierung* an der FHNW.
 
 
## 📝 Analysis
 
### Motivation
 
Wir pendeln alle regelmässig mit dem ÖV, unter anderem an die FHNW nach
Olten. Vor jedem Abokauf stellt sich dieselbe Frage: Lohnt sich ein GA, oder
reicht ein Halbtax? Und was bringt eigentlich Halbtax PLUS? Die Antwort hängt
von vielen Faktoren ab und ist von Hand mühsam zu berechnen. Als Vorbild
diente uns der Abo-Vergleich auf travelcards.ch. Das Projekt verbindet ein
Alltagsproblem mit den Inhalten des Kurses: Eingaben, Berechnungen,
Validierung und Dateiverarbeitung.
 
### Problem
 
Wer regelmässig mit dem ÖV pendelt, weiss oft nicht, welches Angebot sich
lohnt. Die Preise hängen vom Alter, von der Klasse und davon ab, wie oft man
welche Strecke fährt. Halbtax PLUS mit seinen Paketen ist zudem schwer zu
vergleichen. Viele bezahlen deshalb mehr als nötig.
 
### Scenario
 
Eine Studentin pendelt viermal pro Woche von Aarau nach Zürich und besucht
einmal im Monat ihre Familie in Basel. Vor der Verlängerung ihres Abos
startet sie den Pendelrechner. Sie wählt eine beliebte Strecke oder erfasst
ihre eigenen, gibt ein Budget für Freizeitfahrten und ihr Geburtsdatum ein
und erhält ein Ranking aller Optionen mit Begründung. Bei Bedarf liest sie
Informationen zu den einzelnen Abos nach, zum Beispiel zur GA-Hinterlegung.
Die Auswertung speichert sie als PDF, und ihre Strecken bleiben für den
nächsten Vergleich gespeichert.
 
### User Stories
 
1. **US1 – Strecke erfassen:** Als Pendler:in möchte ich Start und Ziel meiner
   Strecke eingeben, damit das Programm weiss, welche Verbindung ich fahre.
2. **US2 – Altersgruppe und Klasse:** Als Benutzer:in möchte ich mein
   Geburtsdatum, die Klasse und ein vorhandenes Halbtax angeben, damit mit
   den richtigen Preisen gerechnet wird.
3. **US3 – Häufigkeit und Preis:** Als Pendler:in möchte ich angeben, wie oft
   und wie viele Monate ich eine Strecke fahre und was eine Hin- und
   Rückfahrt kostet, damit meine Fahrtkosten pro Jahr berechnet werden.
4. **US4 – Reisebudget:** Als Benutzer:in möchte ich ein Budget für
   unregelmässige Fahrten eingeben, damit auch Freizeitfahrten zählen.
5. **US5 – Übersicht:** Als Benutzer:in möchte ich eine Übersicht meiner
   Strecken und Kosten sehen, damit ich meine Eingaben prüfen kann.
6. **US6 – Vergleich:** Als Benutzer:in möchte ich alle Optionen als Ranking
   sehen, damit ich das günstigste Angebot erkenne.
7. **US7 – Begründung:** Als Benutzer:in möchte ich verstehen, warum eine
   Option empfohlen wird, wie knapp der Unterschied ist und was die
   einzelnen Abos bieten, damit ich sicher entscheiden kann.
8. **US8 – PDF-Auswertung:** Als Benutzer:in möchte ich die Auswertung als
   PDF speichern, damit ich sie ausdrucken oder weitergeben kann.
9. **US9 – Daten speichern:** Als Benutzer:in möchte ich meine Strecken
   speichern und später wiederverwenden, ergänzen oder löschen, damit ich
   nicht alles neu eingeben muss.
 
### Use Cases
 
- Beliebte Strecke auswählen
- Eigene Strecke erfassen
- Gespeicherte Strecken anzeigen, ergänzen oder löschen
- Abos vergleichen und Empfehlung mit Begründung anzeigen
- Informationen zu GA, Halbtax, Halbtax PLUS und Einzelbilletten anzeigen
- Auswertung als PDF speichern
 
 
## ✅ Project Requirements
 
### 1. Interactive App (Console Input)
 
Das Programm läuft vollständig in der Konsole und wird über ein Hauptmenü
bedient:
 
```
[1] Beliebte Strecken auswählen
[2] Eigene Strecke hinzufügen
[3] Gespeicherte Strecken anzeigen
[4] Gespeicherte Strecke löschen
 
[0] Programm beenden
```
 
**Ablauf einer Berechnung:**
 
1. Strecken erfassen oder auswählen (Start, Ziel, Fahrten pro Woche oder
   Monat, Anzahl Monate, Preis für Hin- und Rückfahrt)
2. Budget für weitere Fahrten eingeben
3. Geburtsdatum, Halbtax ja/nein und Klasse eingeben. Das Alter und die
   Altersgruppe berechnet das Programm selbst.
4. Übersicht der Fahrtkosten pro Jahr
5. Ranking aller Optionen, Begründung der Empfehlung
6. Auf Wunsch Informationen zu jeder Option
7. Auf Wunsch PDF-Auswertung, eigene Strecken werden gespeichert
 
**Beispiel mit den Demodaten:**
 
```
Kostenvergleich pro Jahr (Preise Stand November 2026)
Die Ersparnis ist im Vergleich zu Einzelbilletten ohne Abo.
----------------------------------------------------------------------
1. GA                   CHF  3495.00  spart CHF 7129.00  <- Beste Option
2. Halbtax PLUS 3000    CHF  4390.00  spart CHF 6234.00  (2 Pakete nötig)
3. Halbtax PLUS 1000    CHF  4502.00  spart CHF 6122.00  (6 Pakete nötig)
4. Halbtax PLUS 2000    CHF  4502.00  spart CHF 6122.00  (3 Pakete nötig)
5. Halbtax              CHF  5502.00  spart CHF 5122.00
6. Kein Abo             CHF 10624.00  spart CHF 0.00
----------------------------------------------------------------------
 
Begründung der Empfehlung
Beste Option:      GA (CHF 3495.00)
Zweitbeste Option: Halbtax PLUS 3000 (CHF 4390.00)
GA ist CHF 895.00 pro Jahr günstiger als Halbtax PLUS 3000.
```
 
### 2. Data Validation
 
Alle Eingaben werden geprüft. Bei einer ungültigen Eingabe erscheint eine
verständliche Meldung, und die Frage wird wiederholt. Beispiele:
 
**Geburtsdatum** (Format TT.MM.JJJJ, gültiges Datum, nicht in der Zukunft):
 
```python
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
```
 
**Beträge** (keine Buchstaben, keine negativen Zahlen, Komma erlaubt):
 
```python
try:
    Betrag = float(Eingabe.replace(",", "."))
 
    if 0 <= Betrag < float("inf"):
        return Betrag
    else:
        print("Bitte gib einen gültigen, nicht negativen Betrag ein.")
 
except ValueError:
    print("Ungültige Eingabe. Bitte gib einen gültigen Betrag ein.")
```
 
**Start und Ziel** (nicht leer, nicht identisch):
 
```python
if Zielpunkt == "":
    print("Bitte gib einen Zielpunkt ein.")
 
elif Zielpunkt.lower() == Startpunkt.lower():
    print("Start- und Zielpunkt dürfen nicht identisch sein.")
```
 
**Weitere Prüfungen:** Anzahl Monate zwischen 1 und 12, nur ganze Zahlen bei
der Häufigkeit, Klasse 1 oder 2, ja/nein-Fragen, gültige Menü- und
Streckennummern beim Auswählen und Löschen.
 
### 3. File Processing
 
**Eingabedatei `beliebte_strecken.json`:** Wird bei Menüpunkt 1 gelesen.
Sie enthält häufige Strecken mit dem Preis für eine Hin- und Rückfahrt in
der 1. und 2. Klasse:
 
```json
[
  {"start": "Zürich HB", "ziel": "Bern",      "preis_2": 106.00, "preis_1": 182.00},
  {"start": "Basel SBB", "ziel": "Zürich HB", "preis_2": 72.00,  "preis_1": 124.00},
  {"start": "Aarau",     "ziel": "Zürich HB", "preis_2": 54.00,  "preis_1": 92.00}
]
```
 
**Ein- und Ausgabedatei `gespeicherte_daten.json`:** Wird nach einer
Berechnung mit eigenen Strecken geschrieben und beim nächsten Start gelesen.
Das Geburtsdatum muss dann nur noch bestätigt werden. Berechnungen mit
beliebten Strecken werden nicht gespeichert, damit die eigenen Strecken
erhalten bleiben. Fehlt die Datei oder ist sie beschädigt, startet das
Programm ohne gespeicherte Daten. Inhalt der Demodaten:
 
```json
{
  "kategorie": "25 Jahre",
  "klasse": 2,
  "geburtsdatum": "12.05.2001",
  "strecken": [
    ["Aarau", "Zürich HB", 4, "w", 10, 54.0, 9360.0],
    ["Basel SBB", "Zürich HB", 1, "m", 12, 72.0, 864.0]
  ],
  "reisebudget": 400.0
}
```
 
**Ausgabedatei `Auswertung/auswertung_JJJJ-MM-TT.pdf`:** Wird auf Wunsch
nach der Berechnung erstellt. Sie enthält Altersgruppe, Klasse, alle
Strecken mit Kosten, das Ranking und die beste Option mit Ersparnis.
 
 
## ⚙️ Implementation
 
### Technology
 
- Python 3.x
- Visual Studio Code / GitHub Codespaces
- Externe Bibliothek: `fpdf2` (nur für die PDF-Auswertung)
 
### Repository Structure
 
```
Gruppenprojekt_Pendlerrechner_FHNW_Grundlagen_Programmieren/
├── main.py                                  # Start, Hauptmenü, Ablauf
├── Strecke_Preis_Budget_Funktionen.py       # US1, US3, US4
├── altersgruppe_vergleich_begründung.py     # US2, US6, US7
├── übersicht_pdf_speichern.py               # US5, US8, US9
├── preise.py                                # Abo-Preise nach Altersgruppe und Klasse
├── beliebte_strecken.json                   # Eingabedatei: beliebte Strecken
├── gespeicherte_daten.json                  # Demodaten / gespeicherte Strecken
├── requirements.txt                         # benötigte Pakete
├── .gitignore
├── Auswertung/                              # wird vom Programm erstellt (PDFs)
└── README.md
```
 
**Aufbau:** Jede Datei enthält die Funktionen von drei User Stories.
`main.py` ruft sie in der richtigen Reihenfolge auf. Die Daten werden über
Parameter und Rückgabewerte (`return`) weitergegeben. So konnten wir
unabhängig voneinander arbeiten und die Teile am Schluss zusammensetzen.
 
### How to Run
 
1. Repository öffnen (lokal in VS Code oder in GitHub Codespaces).
2. Im Terminal die benötigten Pakete installieren:
```
python -m pip install -r requirements.txt
```
3. Programm starten:
```
python main.py
```
4. Die Frage nach der Installation mit `ja` beantworten.
 
### Demo
 
Das Repository enthält Demodaten (`gespeicherte_daten.json`): eine
25-jährige Pendlerin, 2. Klasse, ohne Halbtax, mit zwei Strecken und
CHF 400 Reisebudget.
 
- **Menüpunkt 3:** zeigt die gespeicherten Demo-Strecken an
- **Menüpunkt 2:** „Gespeicherte Daten laden?“ mit `ja` beantworten,
  dann `f` (fertig), das Geburtsdatum mit `ja` bestätigen, Halbtax `nein`,
  Klasse `2`. Das Programm empfiehlt das GA für 25-Jährige.
- **Im Infomenü** mit `1` die Informationen zum GA 25 und zur Hinterlegung
  anzeigen
- **Menüpunkt 1:** eine beliebte Strecke wählen, z. B. Olten–Bern
 
### Libraries Used
 
| Bibliothek | Art | Wofür |
|---|---|---|
| `os` | Standardbibliothek | Pfade bilden, Ordner `Auswertung` erstellen, gespeicherte Daten löschen |
| `json` | Standardbibliothek | beliebte Strecken lesen, Daten speichern und laden |
| `datetime` | Standardbibliothek | Alter aus dem Geburtsdatum berechnen, Datum im PDF-Dateinamen |
| `fpdf2` | extern | Auswertung als PDF speichern. Python hat keine eingebaute PDF-Funktion, darum braucht es dieses Paket. |
 
### Annahmen und Einschränkungen
 
- **Preise:** Alle Preise stammen von sbb.ch, Stand November 2026 (gültig bis
  12.12.2026). Sie sind in `preise.py` und `beliebte_strecken.json` fest
  hinterlegt und müssen bei Preisänderungen dort angepasst werden.
- **Altersgruppen:** Kind 6–15, Jugend 16–24, 25 Jahre, Erwachsene 26–64,
  Senior ab 65. Kinder unter 6 Jahren reisen in Begleitung gratis, dazu
  zeigt das Programm nur einen Hinweis.
- **Halbtax PLUS:** Das Programm rechnet mit ganzen Paketen. Ist ein Guthaben
  aufgebraucht, muss ein neues Paket gekauft werden. Nicht gebrauchtes
  eigenes Geld wird zurückerstattet, der Bonus verfällt.
- **GA-Hinterlegung:** Das GA kann höchstens 30 Tage pro Abojahr gratis
  hinterlegt werden. Die Gutschrift beträgt GA-Preis × Tage / 365.
- **Nicht berücksichtigte Angebote:**
 
| Angebot | Grund für den Ausschluss |
|---|---|
| Streckenabo | Der Preis hängt von Start, Ziel und Tarifzonen ab und lässt sich nicht einfach hinterlegen. Das war für den Umfang dieses Projekts zu kompliziert. |
| GA Familia (Partner, Kinder, Jugendliche) | Preis hängt davon ab, ob bereits jemand im Haushalt ein GA besitzt. Dafür wären zusätzliche Fragen zum Haushalt nötig. |
| GA Duo Partner | Gilt nur in Kombination mit dem GA einer zweiten Person. |
| GA für Menschen mit Behinderung | Setzt einen Anspruch auf IV-Leistungen voraus, der im Programm nicht abgefragt wird. |
| GA Seniorin ab 64 | Vereinfachung: Das Senioren-GA gilt im Programm für alle ab 65 Jahren. |
 
 
## 📋 Projektmanagement
 
**Vorgehen:**
 
- Zuerst haben wir gemeinsam die Projektidee gewählt und neun User Stories
  mit Akzeptanzkriterien geschrieben.
- Jedes Gruppenmitglied hat drei User Stories übernommen. Wir haben sie so
  verteilt, dass jede Person in einer eigenen Datei unabhängig arbeiten
  konnte.
- Die Preise haben wir in einer gemeinsamen Datei (`preise.py`) hinterlegt,
  damit alle mit denselben Werten rechnen.
- Abgesprochen haben wir uns über WhatsApp, den Code haben wir über GitHub
  geteilt.
 
**Herausforderungen und Lösungen:**
 
| Herausforderung | Lösung |
|---|---|
| Die Gruppe wurde von vier auf drei Personen verkleinert. | Wir haben die User Stories neu auf neun reduziert und auf drei Personen verteilt. |
| Das Repository musste neu aufgesetzt werden, weil Dateien überschrieben wurden. | Neues Repository erstellt. Seither gilt: Jede Person bearbeitet nur ihre eigene Datei, `main.py` wird abgesprochen. |
| Die drei Teile mussten zusammenpassen. | Klare Schnittstellen: Jede Datei gibt ihre Ergebnisse mit `return` zurück, `main.py` verbindet alles. |
| Imports funktionierten nicht, weil Dateinamen nicht übereinstimmten. | Einheitliche Dateinamen festgelegt und Imports gemeinsam geprüft. |
| Die Regeln von Halbtax PLUS und der GA-Hinterlegung waren komplizierter als gedacht. | Die Regeln auf sbb.ch nachgelesen und im Programm vereinfacht umgesetzt (ganze Pakete, max. 30 Tage Hinterlegung). |
| Der Umfang wurde zu gross (z. B. Streckenabo). | Bewusst gestrichen und unter Einschränkungen dokumentiert. |
 
 
## 👥 Team & Contributions
 
| Name | Contribution |
|---|---|
| Dominique Stebler | US1, US3, US4: Strecken erfassen, Häufigkeit und Preis, Reisebudget, Eingabefunktionen (`Strecke_Preis_Budget_Funktionen.py`), Hauptmenü |
| Anthony Anello | US2, US6, US7: Geburtsdatum und Altersgruppe, Vergleich der Optionen, Begründung und Infomenü (`altersgruppe_vergleich_begründung.py`), Preisdatei (`preise.py`) |
| Elangeswaran Kanistan | US5, US8, US9: Übersicht, PDF-Auswertung, Daten speichern und laden, beliebte Strecken (`übersicht_pdf_speichern.py`) |
 
 
## 📝 License
 
This project is provided for **educational use only** as part of the Programming Foundations module.  
[MIT License](LICENSE)
 
