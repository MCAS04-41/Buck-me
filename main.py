
import random

LIMIT = 100000
BOTS = ["Emil", "Mattia"]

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


def eintrag(spiel, art, von, an, betrag, status="Ausgeführt"):
    zahlung = {
        "Art": art,
        "Von": von,
        "An": an,
        "Betrag": betrag,
        "Status": status
    }
    spiel["Verlauf"].append(zahlung)
    return zahlung


def wartende_pruefen(spiel):
    # Für jedes Konto die ältesten wartenden Zahlungen zuerst prüfen.
    for name, konto in spiel["Konten"].items():
        for zahlung in spiel["Verlauf"]:
            if zahlung["An"] == name and zahlung["Status"] == "Ausstehend":
                if konto["Bank"] + zahlung["Betrag"] > LIMIT:
                    break

                konto["Bank"] += zahlung["Betrag"]
                zahlung["Status"] = "Ausgeführt"


def einzahlen(spiel, name, betrag):
    konto = spiel["Konten"][name]
    if betrag <= 0 or betrag > konto["Bargeld"]:
        return "Betrag ungültig oder zu wenig Bargeld."
    if konto["Bank"] + betrag > LIMIT:
        return "Das Kontolimit beträgt 100000 Dollar."

    konto["Bargeld"] -= betrag
    konto["Bank"] += betrag
    eintrag(spiel, "Einzahlung", name, name, betrag)
    return "Geld eingezahlt."



def abheben(spiel, name, betrag):
    konto = spiel["Konten"][name]

    if betrag <= 0 or betrag > konto["Bank"]:
        return "Betrag ungültig oder zu wenig Bankguthaben."

    konto["Bank"] -= betrag
    konto["Bargeld"] += betrag
    eintrag(spiel, "Einzahlung", name, name, betrag)

    wartende_pruefen(spiel)
    return "Geld abgehoben"



def ueberweisen(spiel, von, an, betrag):
    if von not in spiel["Konten"] or an not in spiel["Konten"]:
        return "Dieses Konto gibt es nicht."
    if von == an:
        return "Wähle eine anderen Empfänger."

    konto = spiel["Konten"][von]

    if betrag <= 0 or betrag > konto["Bank"]:
        return "Betrag ungültig oder zu wenig Bankguthaben."

    konto["Bank"] -= betrag
    zahlung = eintrag(
    spiel, "Überweisung", von, an, betrag, "Austehend"
    )

    wartende_pruefen(spiel)
    return( f"{von} an {an}: {betrag} Dollar, {zahlung['Status']}")

def sparen(spiel, name, betrag):
    konto = spiel["Konten"][name]

    if betrag <= 0 or betrag > konto["Bank"]:
        return "Betrag ungültig oder zu wenig Bankguthaben."

    konto["Bank"] -= betrag
    spiel["Sparen"] += betrag
    eintrag(spiel, "Buck yourself", name, "Family Savings", betrag)

    wartende_pruefen(spiel)
    return f"{name} hat {betrag} Dollar dauerhaft gespart."

def bots_runde(spiel):
    for bot in BOTS:
        aktion = random.choice(["Senden", "Sparen", "Warten"])
        maximum = min(5000, spiel["Konten"][bot]["Bank"])

        if aktion == "Warten" or maximum == 0:
            print(f"{bot} setzt aus.")
        else:
            betrag = random.randint(1, maximum)

            if aktion == "Sparen":
                print(sparen(spiel, bot, betrag))
            else:
                empfaenger = ["Du", "Emil", "Mattia"]
                empfaenger.remove(bot)
                ziel = random.choice(empfaenger)
                print(ueberweisen(spiel, ziel, bot, betrag))

def betrag_eintragen():
    while True:
        try:
            betrag = int(input("Ganze Dollar (0 = zurück): "))
            if betrag >= 0:
                return betrag
        except ValueError:
            pass

        print("Bitte eine ganze Zahl ab 0 eingeben.")


def anzeige(spiel, auswahl):
    if auswahl == "1":
        for name, konto in spiel["Konten"].items():
            print(f"{name}")
            print(f"Bank: {konto['Bank']} Dollar")
            print(f"Bargeld: {konto['Bargeld']} Dollar")

            offen = 0
            for zahlung in spiel["Verlauf"]:
                if zahlung["An"] == name and zahlung["Status"] == "Ausstehend":
                    offen += zahlung["Betrag"]

            print(f"Ausstehende Eingänge: {offen} Dollar")

        print(f"\nFamily Savings: {spiel['Sparen']} Dollar")
        print("Dieses Geld kann niemand zurückholen.")

    else:
        if not spiel["Verlauf"]:
            print("Noch keine Transaktionen.")
        for zahlung in spiel["Verlauf"]:

            print(f"{zahlung['Art']}")
            print(f"{zahlung['Von']} an {zahlung['An']}")
            print(f"{zahlung['Betrag']} Dollar, {zahlung['Status']}")

def hauptprogramm():
        spiel = neuer_spielstand()
        print("Willkommen bei BuckMe!")
        print("Dein Account heisst Du. Kein Speichern des Spielstands.")

        while True:
            print("1 Übersicht")
            print("2 Bargeld einzahlen")
            print("3 Bargeld abheben")
            print("4 Geld überweisen")
            print("5 Buck Yourself / Family Savings")
            print("6 Transaktionsverlauf")
            print("7 Bot-Runde")
            print("0 Beenden")

            auswahl = input("Auswahl: ").strip()

            if auswahl == "0":
                break

            elif auswahl in ["1", "6"]:
                anzeige(spiel, auswahl)

            elif auswahl == "7":
                bots_runde(spiel)

            elif auswahl in ["2", "3", "4", "5"]:
                if auswahl == "4":
                    ziel = input("Empfänger: Emil oder Mattia (0 = zurück): ")
                    ziel = ziel.strip().title()

                    if ziel not in BOTS:
                        print("Abgebrochen: kein gültiger Empfänger.")
                        continue

                betrag = betrag_eintragen()

                if betrag == 0:
                    continue

                if auswahl == "2":
                    print(einzahlen(spiel, "Du", betrag))

                elif auswahl == "3":
                    print(abheben(spiel, "Du", betrag))

                elif auswahl == "4":
                    print(ueberweisen(spiel, "Du", ziel, betrag))

                elif auswahl == "5":
                    antwort = input("Nicht rückholbar! Sparen? (ja/nein): ")

                    if antwort.strip().lower() == "ja":
                        print(sparen(spiel, "Du", betrag))

            else:
                print("Ungültige Auswahl.")

if __name__ == "__main__":
    hauptprogramm()