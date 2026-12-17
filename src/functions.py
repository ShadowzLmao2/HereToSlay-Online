import sys
sys.dont_write_bytecode = True

from config import *
from random import randint, shuffle, getrandbits
from cards import *
from strings import *

def confirmationBox(message) -> bool:
    print(message)
    #create a yes or no box with the message given (taken from strings.py)
    return True #temporarily true, needs user input

def flipCoin(count: int = 1, stopOnTails: bool = False) -> int:
    if not stopOnTails or count == 1:
        return getrandbits(1)
    elif stopOnTails:
        headCount = 0
        while tails == False:
            coinFlip = getrandbits(1)
            if coinFlip == 0: 
                tails = True
            headCount += coinFlip
        return headCount
    elif count < 1:
        for i in range(count):
            coinFlip += getrandbits(1)
        return coinFlip

def chooseHero() -> int:
    index = int(input("Choose a hero: "))
    return index

def chooseMonster() -> int:
    while index < 0 or index > 3:
        index = int(input("Choose a monster: "))
    return index

def chooseClass():
    while cardClass < 1 or cardClass > 11:
        cardClass = int(input("Choose a class: "))
        match(cardClass):
            case 1:
                return heroClass.Thief
            case 2:
                return heroClass.Guardian
            case 3:
                return heroClass.Ranger
            case 4:
                return heroClass.Fighter
            case 5:
                return heroClass.Bard
            case 6:
                return heroClass.Wizard
            case 7:
                return heroClass.Berserker
            case 8:
                return heroClass.Necromancer
            case 9:
                return heroClass.Warrior
            case 10:
                return heroClass.Druid
            case 11:
                return heroClass.Sorcerer

def askPlayer(output: str = "") -> bool: #A yes or no prompt
    if bool(input(output)): return True
    return False