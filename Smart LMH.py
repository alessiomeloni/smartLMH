import sys
import numpy as np
import datetime
from art import *
from colorama import init, Fore, Back, Style
from termcolor import colored
init()

def leverage_calculator(leverage):
    a = np.array([[1, -leverage], [1,1]])
    b = np.array([0, 100])
    x = np.linalg.solve(a, b)
    return x

def save(farm, collateral, fee, margin_wallet):
    date = datetime.datetime.now()
    date = date.strftime("%d-%m-%Y %H-%M-%S")
    file_name = (f"LMH-{date}.txt")
    out = f"LMH-{date}\n\nFarm: {farm}\nCollateral: {collateral}\nFee: {fee}\nMargin Wallet[collateral+fee]: {margin_wallet}"
    with open(file_name, "w") as f:
        f.write(out)
    print(chr(27) + "[2J")
    input("Salvataggio effettuato!")
    return

def output(farm, collateral, fee, margin_wallet):
    print(chr(27) + "[2J")
    print(Style.RESET_ALL)
    print(Fore.GREEN)
    tprint("OUTPUT")
    print(Fore.MAGENTA)
    print(f"Farm: {farm}")
    print(f"Collateral: {collateral}")
    print(f"Fee: {fee}")
    print(f"Margin Wallet[collateral+fee]: {margin_wallet}")

    while True:
        print(Fore.YELLOW)
        choice = input("Vuoi Salvare questi dati su un file?[y/n]> ").lower()
        if choice == "y":
            save(farm, collateral, fee, margin_wallet)
            break
        if choice == "n":
            menu()
        else:
            pass
    return


def calculator():
    print(chr(27) + "[2J")
    print(Style.RESET_ALL)
    print(Fore.GREEN)
    tprint("CALCULATOR")
    print(Fore.YELLOW)
    budget = float(input("Budget:> "))
    leverage = float(input("Leva:> "))
    daily_fee_interest = float(input("Costo posizione giornaliero:> "))
    position_lifetime = float(input("Durata della posizione[mesi]:> "))*30.417

    distribution = leverage_calculator(leverage)

    farm = distribution[0]*(budget/100)
    collateral = distribution[1]*(budget/100)
    fee = (daily_fee_interest*(collateral/100))*position_lifetime
    margin_wallet = collateral+fee

    output(farm, collateral, fee, margin_wallet)
    return

def menu():
    while True:
        print(chr(27) + "[2J")
        print(Style.RESET_ALL)
        print(Fore.GREEN)
        tprint("SMART LMH", font="random")
        print(Fore.MAGENTA)
        print("[1]-> Avvia il calcolatore")
        print("[0]-> Esci")
        print(Fore.YELLOW)
        choice = None
        choice = int(input("?> "))
        if choice == 1:
            calculator()
        if choice == 0:
            sys.exit()
        elif choice != None and choice>1:
            print(Back.RED)
            print(Fore.BLACK)
            print("Opzione inesistente!")

    return

if __name__ == '__main__':
    menu()
