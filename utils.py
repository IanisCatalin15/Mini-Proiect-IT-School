import json
from typing import List, Dict


def save_json(data: List[Dict], db_file: str) -> None:
    """
    Salveaza lista de angajati in fisier JSON.
    """
    with open(db_file, "w") as file_name:
        json.dump(data, file_name, indent=4)


def json_reader(db_file: str) -> List[Dict]:
    """
    Citeste si returneaza continutul fisierului JSON.
    """
    with open(db_file, "r") as file_name:
        return json.load(file_name)


def def_departament() -> str:
    """
    Permite utilizatorului sa aleaga un departament valid.
    """
    while True:
        try:
            departament: int = int(input("Departament 1: IT 2: HR: "))

            if departament == 1:
                return "IT"
            elif departament == 2:
                return "HR"
            else:
                print("Trebuie 1 sau 2")

        except ValueError:
            print("Trebuie sa introduci un numar")


def def_senior() -> str:
    """
    Permite utilizatorului sa aleaga nivelul de senioritate.
    """
    while True:
        try:
            senior: int = int(input("Nivel 1: Junior 2: Mid 3: Senior: "))

            if senior == 1:
                return "Junior"
            elif senior == 2:
                return "Mid"
            elif senior == 3:
                return "Senior"
            else:
                print("Trebuie 1, 2 sau 3")

        except ValueError:
            print("Trebuie un numar")