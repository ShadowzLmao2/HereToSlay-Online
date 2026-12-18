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

def flipCoin(count: int = 1, stopOnTails: bool = False): #No declaration because it returns a bool when only flipped once
    headCount = 0
    if not stopOnTails and count == 1:
        return bool(getrandbits(1))
    elif count < 1:
        for i in range(count):
            headCount += getrandbits(1)
        return headCount
    elif stopOnTails:
        while tails == False:
            coinFlip = getrandbits(1)
            if coinFlip == 0: 
                tails = True
            headCount += coinFlip
        return headCount

def chooseHand(canCancel: bool = True) -> tuple[int,bool]: #This function handles the input on the UI side
    #-1 is for cancelling, -2 is for undeclared
    index = -2
    while (index == -1 and not canCancel) or index == -2:
        index = int(input("Choose a card from hand: "))
    if not canCancel: cancelled = False
    elif index == -1: cancelled = True
    return index, cancelled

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
