import string
import random

# def funkcja():
#     """
#     opis funkcji:
#     """    
#     imie = "imie"
#     wiek = 15
#     print(F"Witaj {imie}, masz {wiek} lat")
#     print(string.digits)
#     print(string.ascii_uppercase)
#     print(string.ascii_letters)
#     a = random.choice([0, 1, 2, 5, 100, 21])
#     print(F"Losowy numer {a}!")

# funkcja()


def numer_rejestracujny():
    """
        Generuje losowy numer rejestracyjny
    """
    cyfry = list(string.digits)
    litery = list(string.ascii_uppercase)
    losowa = random.choice(cyfry + litery)

    lista = ["LU"]

    for _ in range(5):
        lista.append(losowa)


    print(lista))

numer_rejestracujny()