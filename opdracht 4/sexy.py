import time
import os


def oefening1():
    os.system("cls")
    print("oefening 1")
    print("geef 2 getallen, ik deel ze")
    try:
        getal1 = int(input("eerste getal: "))
        getal2 = int(input("tweede getal: "))
        # zelf gooien, anders crasht ie gewoon op / 0
        if getal2 == 0:
            raise ZeroDivisionError
        resultaat = getal1 / getal2
    except ValueError:
        print("je moet een getal invoeren, geen tekst")
    except ZeroDivisionError:
        print("je kan niet door 0 delen")
    else:
        print("uitkomst:", resultaat,)
    time.sleep(2)
    menu()

def oefening2():
    os.system("cls")
    print("oefening 2")
    print("ik probeer gegevens.txt te openen")
    try:
        bestand = open("gegevens.txt", "r")
        inhoud = bestand.read()
        bestand.close()
    except FileNotFoundError:
        print("bestand niet gevonden. zet gegevens.txt in dezelfde map")
    else:
        print("inhoud:")
        print(inhoud)
    time.sleep(3)
    menu()

def oefening3():
    os.system("cls")
    print("oefening 3")
    print("blijf typen tot het een getal is")
    while True:
        try:
            getal = int(input("geef een getal: "))
        except ValueError:
            print("dat is geen getal, probeer nog een keer")
        else:
            print("oke, je getal is", getal)
            break
    time.sleep(2)
    menu()

def oefening4():
    os.system("cls")
    print("oefening 4")
    games = {
        "cs": "counter strike",
        "gta": "gta v",
        "mc": "minecraft",
        "fifa": "fifa 23"
    }
    print("sleutels:", "cs, gta, mc, fifa")
    sleutel = input("welke sleutel wil je: ").lower()
    try:
        print("dat is", games[sleutel])
    except KeyError:
        print("die sleutel zit er niet in")
    time.sleep(2)
    menu()


def oefening5():
    os.system("cls")
    print("oefening 5")
    bestand = None
    try:
        bestand = open("gegevens.txt", "r")
    except FileNotFoundError:
        print("bestand niet gevonden")
    else:
        inhoud = bestand.read()
        print(inhoud)
    finally:
        if bestand != None:
            bestand.close()
        print("Programma afgelopen")
    time.sleep(3)
    menu()

def menu():
    os.system("cls")
    print("exception handling")
    print("1. delen")
    print("2. bestand openen")
    print("3. getal vragen tot het klopt")
    print("4. dictionary")
    print("5. else en finally")
    print("6. stop")
    keuze = input("maak een keuze: ")

    if keuze == "1":
        oefening1()
    elif keuze == "2":
        oefening2()
    elif keuze == "3":
        oefening3()
    elif keuze == "4":
        oefening4()
    elif keuze == "5":
        oefening5()
    elif keuze == "6":
        print("thx later")
        time.sleep(1)
        exit()
    else:
        print("dat is geen keuze")
        time.sleep(1)
        menu()


while True:
    menu()
