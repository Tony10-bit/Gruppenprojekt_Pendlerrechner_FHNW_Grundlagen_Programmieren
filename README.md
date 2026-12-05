# Pendelrechner – FHNW

## Projektbeschreibung

Der Pendelrechner ist ein Python-basiertes Programm, das im Rahmen des Moduls Grundlagen Programmieren an der Fachhochschule Nordwestschweiz (FHNW) entwickelt wird.

Das Ziel des Programms ist es, Benutzer dabei zu unterstützen, das kostengünstigste ÖV-Angebot für ihr individuelles Reiseverhalten innerhalb der Schweiz zu finden.

Anhand der eingegebenen Strecken, der Fahrhäufigkeit, der Nutzungsdauer, des Alters und der gewünschten Wagenklasse werden die jährlichen Mobilitätskosten berechnet und verschiedene Abonnementmodelle miteinander verglichen.

## Funktionen

- Benutzerfreundliches Hauptmenü mit ASCII-Design
- Auswahl vordefinierter, beliebter Strecken (geplant)
- Erfassung individueller Strecken
- Eingabe der wöchentlichen oder monatlichen Fahrhäufigkeit
- Individuelle Nutzungsdauer zwischen 0 und 12 Monaten
- Automatische Altersberechnung anhand des Geburtsdatums
- Berücksichtigung eines bereits vorhandenen Halbtax-Abonnements
- Auswahl zwischen erster und zweiter Klasse
- Berechnung der jährlichen Mobilitätskosten
- Vergleich und Empfehlung des günstigsten Abonnements
- Überprüfung von Benutzereingaben mit verständlichen Fehlermeldungen
- Anzeigen, Speichern und Löschen erfasster Strecken (in Entwicklung)
- Export der Auswertung als PDF-Dokument (in Entwicklung)

## Berücksichtigte ÖV-Angebote

- Einzelbillette ohne Abonnement
- Halbtax
- Halbtax PLUS 1000
- Halbtax PLUS 2000
- Halbtax PLUS 3000
- Generalabonnement (GA)
- Streckenabonnement (geplant)

## Installation

Voraussetzung für die Nutzung des Programms ist eine installierte Python-3-Version.

Vor dem erstmaligen Programmstart müssen die benötigten Python-Bibliotheken installiert werden. Führe dazu folgenden Befehl im Terminal aus:

`pip install -r requirements.txt`

Diese Bibliotheken werden unter anderem für die Erstellung von PDF-Dokumenten benötigt.

Anschliessend kann das Programm gestartet werden:

`python main.py`

## Bedienung

Beim Programmstart erscheint ein Hauptmenü, über das die gewünschten Funktionen ausgewählt werden können.

| Auswahl | Funktion |
|---|---|
| 1 | Beliebte Strecken auswählen |
| 2 | Eigene Strecke hinzufügen |
| 3 | Gespeicherte Strecken anzeigen |
| 4 | Gespeicherte Strecke löschen |
| 5 | Abonnementvergleich durchführen (geplant) |
| 0 | Programm beenden |

Ungültige oder fehlende Eingaben werden erkannt. Der Benutzer erhält eine verständliche Rückmeldung und wird erneut zur Eingabe aufgefordert.

## Datenbasis und Einschränkungen

Die hinterlegten Abonnementpreise basieren gemäss der verwendeten Preisdatei auf den SBB-Tarifen vom November 2026.

Die Berechnungen dienen als Orientierung und stellen keine verbindliche Tarifauskunft dar. Individuelle Vergünstigungen, Spezialangebote und regionale Tarifabweichungen werden nicht vollständig berücksichtigt.

Das Programm ist ein eigenständiges Studienprojekt und kein offizielles Produkt der SBB.

## Entwicklungsstatus

Das Projekt befindet sich aktuell in der Entwicklungsphase. Einzelne Funktionen werden laufend ergänzt, verbessert und getestet.

## Projektinformationen

- Hochschule: FHNW
- Studiengang: Wirtschaftsinformatik
- Modul: Grundlagen Programmieren
- Programmiersprache: Python
- Semester: Herbstsemester 2026
- Versionsverwaltung: GitHub
