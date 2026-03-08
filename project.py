
# Sa se scrie un program care tine evidenta angajatilor dintr-o companie.
# Informatiile pe care trebuie sa le retinem despre un angajat sunt urmatoarele:
# 	1) CNP
# 	2) Nume
# 	3) Prenume
# 	4) Varsta
# 	5) Salar
# 	6) Departament
# 	7) Senioritate (junior, mid, senior)

# Informatiile despre angajati trebuie sa fie stocate intr-un fisier astfel incat sa poata fi accesate si modificate ulterior.

# Criterii notare:
#     - 0.5p  documentare cod (docstrings, comentarii) -- FACUTA CU AI
#     - 0.5p  type hints -- FACUTA CU AI
#     - 1p    modularitate (impartirea codului in functii, module, etc)
#     - 1p    naming conventions (denumire variabile, denumire functii, etc)
#     - 1p    error handling (try-except, validare integritate date *, etc)
#     - 1p    salvarea datelor intr-un fisier (citire/scriere)
#     - 0.5p  adaugare angajati
#     - 0.5p  afisare angajati
#     - 0.5p  cautare angajat
#     - 0.5p  modificare date angajat
#     - 0.5p  stergere angajat
#     - 0.5p  calcul cost total salarii companie
#     - 0.5p  calcul cost total salarii departament
#     - 0.5p  calcul fluturas salarial
#     - 0.5p  afisarea angajatilor pe baza senioritatii
#     - 0.5p  afisarea angajatilor pe baza departamentului

# 	* Verificare integriatate date (parametrii introdusi sa fie corespunzatori)
# 		- Exemple:
# 			- CNP sa fie de lungime corespunzatoare si sa contina doar cifre
# 			- Varsta sa fie mai mare de 18 ani
# 			- Salarul sa fie mai mare decat minimul pe economie (4050)
# 			- etc

# Termen limita: Sambata 6 martie 2026 ora 23:59
# Lucrul in echipa pentru acest proiect este permis, dar fiecare membru trebuie sa predea o versiune individuala a proiectului,
# care sa fie diferita de cea a colegilor sai (de exemplu, prin adaugarea unor functionalitati suplimentare sau prin implementarea intr-un mod diferit a functionalitatilor cerute).
# Pentru persoanele care depasesc termenul limita se vor scadea cate 0.25p pentru fiecare zi de intarziere.
# Maximul de zile de intarziere este de 14 zile, dupa care proiectul nu va mai fi acceptat, iar nota va fi 1.
import os
import utils
from typing import List, Dict


DB_FILE = "persoane.json"

if not os.path.exists(DB_FILE):
    utils.save_json([], DB_FILE)

def validare_cnp(cnp: str) -> bool:
    """
    Verifica daca CNP-ul are 13 cifre si contine doar cifre
    """
    return cnp.isdigit() and len(cnp) == 13

def adauga() -> None:
    """
    Adauga un nou angajat in fisierul JSON.
    """
    data = utils.json_reader(DB_FILE)

    cnp_input: str = input("CNP: ")

    if not validare_cnp(cnp_input):
        print("CNP trb sa aiba 13 cifre")
        return

    cnp: int = int(cnp_input)

    for persoana in data:
        if persoana["cnp"] == cnp:
            print("CNP exista deja")
            return

    nume: str = input("Nume: ").capitalize()
    prenume: str = input("Prenume: ").capitalize()

    try:
        varsta: int = int(input("Varsta: "))
        if varsta < 18:
            print("Varsta minima este 18")
            return
    except ValueError:
        print("Varsta invalida")
        return

    try:
        salariu: int = int(input("Salariu brut: "))
        if salariu < 4050:
            print("Salariul minim este 4050")
            return
    except ValueError:
        print("Salariu invalid")
        return

    departament: str = utils.def_departament()
    senioritate: str = utils.def_senior()

    persoana = {
        "cnp": cnp,
        "nume": nume,
        "prenume": prenume,
        "varsta": varsta,
        "salariu": salariu,
        "departament": departament,
        "senioritate": senioritate
    }

    data.append(persoana)
    utils.save_json(data, DB_FILE)

    print("Persoana adaugata cu succes")

def cauta_pers() -> None:
    """
    Cauta un angajat dupa CNP.
    """
    data = utils.json_reader(DB_FILE)
    cnp_input: str = input("CNP: ")

    if not validare_cnp(cnp_input):
        print("CNP invalid")
        return

    cauta: int = int(cnp_input)

    for persoana in data:
        if persoana["cnp"] == cauta:
            print(persoana)
            return

    print("Persoana nu a fost gasita")

def modifica_persoane() -> None:
    """
    Modifica datele unui angajat dupa CNP.
    """
    data = utils.json_reader(DB_FILE)
    cnp_input: str = input("CNP: ")

    if not validare_cnp(cnp_input):
        print("CNP invalid")
        return

    cauta: int = int(cnp_input)

    for persoana in data:
        if persoana["cnp"] == cauta:

            try:
                modificari: int = int(input("1: Nume\n""2: Prenume\n""3: Varsta\n""4: Salariu\n""5: Departament\n""6: Senioritate\n"))
            except ValueError:
                print("Optiune invalida")
                return

            if modificari == 1:
                persoana["nume"] = input("Nume nou: ").capitalize()

            elif modificari == 2:
                persoana["prenume"] = input("Prenume nou: ").capitalize()

            elif modificari == 3:
                try:
                    varsta = int(input("Varsta noua: "))
                    if varsta < 18:
                        print("Varsta minima este 18")
                        return
                    persoana["varsta"] = varsta
                except ValueError:
                    print("Varsta invalida")
                    return

            elif modificari == 4:
                try:
                    salariu = int(input("Salariu nou: "))
                    if salariu < 4050:
                        print("Salariul minim este 4050")
                        return
                    persoana["salariu"] = salariu
                except ValueError:
                    print("Salariu invalid")
                    return

            elif modificari == 5:
                persoana["departament"] = utils.def_departament()

            elif modificari == 6:
                persoana["senioritate"] = utils.def_senior()

            else:
                print("Optiune invalida")
                return

            utils.save_json(data, DB_FILE)
            print("Modificare salvata")
            return

    print("Persoana nu exista")


def delete_pers() -> None:
    """
    Sterge un angajat dupa CNP.
    """
    data = utils.json_reader(DB_FILE)
    cnp_input: str = input("CNP: ")

    if not validare_cnp(cnp_input):
        print("CNP invalid")
        return

    cauta: int = int(cnp_input)

    for persoana in data:
        if persoana["cnp"] == cauta:
            data.remove(persoana)
            utils.save_json(data, DB_FILE)
            print("Persoana stearsa")
            return

    print("Persoana nu exista")


def afisare() -> None:
    """
    Afiseaza toti angajatii din baza de date.
    """
    data: List[Dict] = utils.json_reader(DB_FILE)

    if not data:
        print("Nu exista angajati in baza de date")
        return

    for persoana in data:
        print(f"CNP: {persoana['cnp']}, Nume: {persoana['nume']}, Prenume: {persoana['prenume']}, Varsta: {persoana['varsta']}, Salariu: {persoana['salariu']}, Departament: {persoana['departament']}, Senioritate: {persoana['senioritate']}")

def total_companie() -> None:
    """
    Calculeaza costul total al salariilor pentru intreaga companie.
    """
    data: List[Dict] = utils.json_reader(DB_FILE)

    total: int = 0

    for persoana in data:
        total += persoana["salariu"]

    print(f"Total companie: {total}")

def total_departament() -> None:
    """
    Calculeaza costul total al salariilor pentru un departament
    """
    data: List[Dict] = utils.json_reader(DB_FILE)
    departament: str = utils.def_departament()

    total: int = sum(
        persoana["salariu"]
        for persoana in data
        if persoana["departament"] == departament
    )

    print(f"Totalul departamentului {departament} este: {total}")

# Formula : Salariu Net = Salariu Brut - CAS (25%) - CASS (10%) - Impozit ( 10% din (Salariu Brut - CAS (25%) - CASS (10%) ) )

def calcul_fluturas() -> None:
    """
    Calculeaza fluturasul salarial pentru un angajat
    Formula:
    Net = Brut - CAS (25%) - CASS (10%) - Impozit (10% din baza)
    """
    data: List[Dict] = utils.json_reader(DB_FILE)

    try:
        cauta: int = int(input("CNP: "))
    except ValueError:
        print("CNP invalid")
        return

    for persoana in data:
        if persoana["cnp"] == cauta:
            brut: float = persoana["salariu"]
            cas: float = brut * 0.25
            cass: float = brut * 0.10
            baza_impozit: float = brut - cas - cass
            impozit: float = baza_impozit * 0.10
            net: float = brut - cas - cass - impozit

            print(f"Persoana {persoana['nume']} are un salariu net de: {net} CAS: {cas} CASS: {cass} Impozit: {impozit}")
            return

    print("Persoana nu exista")


def afis_sen() -> None:
    """
    Afiseaza angajatii in functie de senioritate
    """
    data: List[Dict] = utils.json_reader(DB_FILE)
    senioritate: str = utils.def_senior()

    gasiti: List[str] = [
        persoana["nume"]
        for persoana in data
        if persoana["senioritate"] == senioritate
    ]

    if not gasiti:
        print("Nu exista angajati cu aceasta senioritate")
        return

    print(f"Nivel {senioritate}: {', '.join(gasiti)}")


def afis_dep() -> None:
    """
    Afiseaza angajatii dintr-un departament
    """
    data: List[Dict] = utils.json_reader(DB_FILE)
    departament: str = utils.def_departament()

    gasiti: List[str] = [
        persoana["nume"]
        for persoana in data
        if persoana["departament"] == departament
    ]

    if not gasiti:
        print("Nu exista angajati in acest departament")
        return

    print(f"Departament {departament}: {', '.join(gasiti)}")

while True:
    print("""
    1: Adaugare angajat
    2: Cautare angajat
    3: Modificare date angajat
    4: Stergere angajat
    5: Afisare angajati
    6: Total salarii companie
    7: Total salarii departament
    8: Fluturas salarial
    9: Afisare dupa senioritate
    10: Afisare dupa departament
    11: Iesire
    """)

    try:
        comanda = int(input("Alege optiunea: "))
    except ValueError:
        print("numar valid")
        continue

    if comanda == 1:
        adauga()
    elif comanda == 2:
        cauta_pers()
    elif comanda == 3:
        modifica_persoane()
    elif comanda == 4:
        delete_pers()
    elif comanda == 5:
        afisare()
    elif comanda == 6:
        total_companie()
    elif comanda == 7:
        total_departament()
    elif comanda == 8:
        calcul_fluturas()
    elif comanda == 9:
        afis_sen()
    elif comanda == 10:
        afis_dep()
    elif comanda == 11:
        print("Ai inchis programul")
        break
    else:
        print("Numar din meniu")




        