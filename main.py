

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
            print(f"{bot} setzen aus.")
        else:
            betrag = random.randint(1, maximum)

            if aktion == "Sparen":
                print(sparen(spiel, bot))
            else:
                empfaenger = ["Du", "Emil", "Mattia"]
                empfaenger.remove(bot)
                ziel = random.choice(empfaenger)
                print(ueberweisen(spiel, ziel, bot, betrag))

def betrag_eintragen():
    while True:
        eingabe = input("Ganze Dollar (0 = zurück): ").strip()

    if eingabe.isdecimal():
        return int(eingabe)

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





