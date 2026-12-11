print("Willkommen bei BuckMe!")

import random

Limit = 100000
Bots = ["Emil", "Mattia"]

def neuer_spielstand():
    return {
        "Konten": {
            "Du": {"Bank": 95000, "Bargeld": 10000},
            "Emil": {"Bank": 50000, "Bargeld": 5000},
            "Mattia": {"Bank": 50000, "Bargeld": 5000}
        },
        "Verlauf" : [],
        "Sparen" : 0
    }


spiel = neuer_spielstand()

print("Willkommen bei BuckMe!")
print(spiel["Konten"]["Du"])


