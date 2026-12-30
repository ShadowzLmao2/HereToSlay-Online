from config import *
from random import randint, shuffle, getrandbits
from cards import *
from strings import *
lazy import secrets

def confirmationBox(message) -> bool:
    print(message)
    #create a yes or no box with the message given (taken from strings.py)
    return True #temporarily true, needs user input

def flipCoin() -> bool:
    return bool(secrets.randbits(1)) #Using this instead of random.getrandbits(1) because it makes it harder to create cheats for the game to predict the RNG

def chooseHand(canCancel: bool = True) -> tuple[int,bool]: #This function handles the input on the UI side
    #-1 is for cancelling, -2 is for undeclared
    index = -2
    cancelled = False
    while (index == -1 and not canCancel) or index == -2:
        index = int(input("Choose a card from hand: "))
    if not canCancel: cancelled = False
    elif index == -1: cancelled = True
    return index, cancelled

def chooseHero() -> int:
    index = int(input("Choose a hero: "))
    return index

def chooseMonster() -> int:
    index = 0
    while index < 1 or index > 3:
        index = int(input("Choose a monster: "))
    return index

def chooseGY() -> int:
    index = 0
    while index < 1 or index > 3:
        index = int(input("Choose a card from the discard pile: "))
    return index

def chooseClass():
    cardClass = 0
    while cardClass < 1 or cardClass > 11:
        cardClass = int(input("Choose a class: "))
        match(cardClass):
            case 0: return heroClass.Fighter
            case 1: return heroClass.Ranger
            case 2: return heroClass.Thief
            case 3: return heroClass.Guardian
            case 4: return heroClass.Ranger
            case 5: return heroClass.Wizard
            case 6: return heroClass.Warrior
            case 7: return heroClass.Druid
            case 8: return heroClass.Berserker
            case 9: return heroClass.Necromancer
            case 10: return heroClass.Sorcerer

def askPlayer(output: str = "") -> bool: #A yes or no prompt
    if bool(input(output)): return True
    return False
