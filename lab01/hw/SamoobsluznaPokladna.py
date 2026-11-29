# Samoobsluzna pokladna
import math

print("----------------- Samoobsluzna pokladna ---------------------")
suma_na_zaplatenie = 125.50
zakaznik_vlozil = 200
print(f"Suma na zaplatenie: {suma_na_zaplatenie}€")
print(f"Zakaznik vlozil: {zakaznik_vlozil}€")

vydavok = zakaznik_vlozil - suma_na_zaplatenie

# 1)--------------------------------------------------------------------------
# tu doplnite podmienku ktora vypise chybovu hlasku, ak zakaznik vlozil menej
# ako bolo potrebne zaplatit a ukonci vykonavanie programu
# https://www.tutorialspoint.com/python/python_if_statement.htm


# TU napis kod


dostupne_platidla = [
    500,
    200,
    100,
    50,
    20,
    10,
    5,
    2,
    1,
    0.5,
    0.2,
    0.1,
    0.05,
    0.02,
    0.01,
]
print(f"Vydavok ({vydavok}€):")
# 2)--------------------------------------------------------------------------
# tu urcite pomocou for cyklu kolko kusov ktorej bankovky/mince je potrebne
# vratit ako vydavok
# vysledok vypisujte postupne do konzoly v tvare napr.:
#                                                       50€ - 1x
#                                                       10€ - 2x
# https://www.tutorialspoint.com/python/python_for_loop.htm


# TU napis kod


# 3)--------------------------------------------------------------------------
# do riesenia zakomponujte tzv. dictionary v ktorom budete uchovavat pocet
# kusov jednotlivych platidiel dostpnych v pokladni
# https://www.tutorialspoint.com/python/python_dictionary.htm

print("----------------- Samoobsluzna pokladna so slovnikom -----------------")


# definicia funkcie pomocou ktorej vypiseme obsah pokladne pred a po vydavani
# https://www.tutorialspoint.com/python/python_functions.htm
def vypis_obsah_pokladne(pokladna):
    print("---- Obsah pokladne:")
    for platidlo, pocet in pokladna.items():
        print(f"{platidlo}€ - {pocet}x")
    print("--------------------")


# obsah pokladne reprezentovany pomocou dictionary
pokladna = {
    500: 1,
    200: 1,
    100: 1,
    50: 0,
    20: 0,
    10: 2,
    5: 5,
    2: 10,
    1: 10,
    0.5: 10,
    0.2: 10,
    0.1: 10,
    0.05: 10,
    0.02: 10,
    0.01: 10,
}

suma_na_zaplatenie = 125.50
zakaznik_vlozil = 200
print(f"Suma na zaplatenie: {suma_na_zaplatenie}€")
print(f"Zakaznik vlozil: {zakaznik_vlozil}€")
vydavok = zakaznik_vlozil - suma_na_zaplatenie

# vypisanie stavu pokladne pred vydavanim
vypis_obsah_pokladne(pokladna)
print(f"Vydavok ({vydavok}€):")


# TU napis kod


# vypisanie stavu pokladne po vydavani
vypis_obsah_pokladne(pokladna)
