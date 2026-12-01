# Preise für den Pendlerrechner (1. und 2. Klasse)
# Quelle: www.sbb.ch, Stand November 2026 (gültig bis 12.12.2026)

PREISSTAND = "November 2026"

# mit Halbtax bezahlt man die Hälfte des Normalpreises
HALBTAX_FAKTOR = 0.5

# Halbtax PLUS: Paket -> (Preis, Guthaben)
# gilt für beide Klassen gleich
PLUS_ERWACHSENE = {
    "PLUS 1000": (800, 1000),
    "PLUS 2000": (1500, 2000),
    "PLUS 3000": (2100, 3000),
}

PLUS_JUGEND = {
    "PLUS 1000": (600, 1000),
    "PLUS 2000": (1125, 2000),
    "PLUS 3000": (1575, 3000),
}

# Preise pro Altersgruppe
# Halbtax kostet in beiden Klassen gleich viel,
# beim GA gibt es einen Preis pro Klasse: {Klasse: Preis}
PREISE = {
    "Kind": {           # 6 bis 15 Jahre
        "halbtax": 0,
        "plus": PLUS_JUGEND,
        "ga": {1: 2850, 2: 1720},
    },
    "Jugend": {         # 16 bis 24 Jahre
        "halbtax": 120,
        "plus": PLUS_JUGEND,
        "ga": {1: 4450, 2: 2780},
    },
    "25 Jahre": {       # genau 25 Jahre (spezielles GA 25-Jährige)
        "halbtax": 190,
        "plus": PLUS_ERWACHSENE,
        "ga": {1: 5670, 2: 3495},
    },
    "Erwachsene": {     # 26 bis 64 Jahre
        "halbtax": 190,
        "plus": PLUS_ERWACHSENE,
        "ga": {1: 6520, 2: 3995},
    },
    "Senior": {         # ab 65 Jahren
        "halbtax": 190,
        "plus": PLUS_ERWACHSENE,
        "ga": {1: 4950, 2: 3040},
    },
}
