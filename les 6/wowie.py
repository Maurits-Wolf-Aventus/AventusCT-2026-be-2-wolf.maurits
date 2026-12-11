import time
import os
import json


def opdracht1():
    os.system("cls")
    print("opdracht 1")
    json_data = '{"naam": "Emma", "leeftijd": 24, "stad": "Den Haag"}'
    data = json.loads(json_data)
    print("stad:",  data["stad"])
    time.sleep(2)
    menu()

def opdracht2():
    os.system("cls")
    print("opdracht 2")
    data = {
        "naam": "maurits",
        "hobby": "games",
        "stad": "apeldoorn"
    }
    with open("data.json", "w") as json_file:
        json.dump(data, json_file, indent=4)
    print("opgeslagen in data.json")
    time.sleep(2)
    menu()

def opdracht3():
    os.system("cls")
    print("opdracht 3")
    with open("data.json", "r") as json_file:
        data = json.load(json_file)
    for sleutel in data:
        print(sleutel, ":", data[sleutel])
    time.sleep(3)
    menu()

def opdracht4():
    os.system("cls")
    print("opdracht 4")
    json_string = '{"naam": "eva", "leeftijd": 28, "hobby": "gamen"}'
    data = json.loads(json_string)
    print(data)
    terug = json.dumps(data, indent=4)
    print(terug)
    time.sleep(3)
    menu()


def opdracht5():
    os.system("cls")
    print("opdracht 5")
    response = '{"temperatuur": 7, "stad": "apeldoorn", "windkracht": 4}'
    weer = json.loads(response)
    print("het is", weer["temperatuur"], "graden in", weer["stad"])
    print("windkracht:", weer["windkracht"],)
    time.sleep(3)
    menu()

def menu():
    os.system("cls")
    print("werken met json")
    print("1. json inlezen")
    print("2. json bestand schrijven")
    print("3. json bestand lezen")
    print("4. json heen en weer")
    print("5. weerbericht")
    print("6. stop")
    keuze = input("maak een keuze: ")

    if keuze == "1":
        opdracht1()
    elif keuze == "2":
        opdracht2()
    elif keuze == "3":
        opdracht3()
    elif keuze == "4":
        opdracht4()
    elif keuze == "5":
        opdracht5()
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
