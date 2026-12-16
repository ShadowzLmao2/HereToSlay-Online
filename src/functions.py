import sys
sys.dont_write_bytecode = True

from config import *
from active_player import *
from random import randint, shuffle, getrandbits
from cards import *
from strings import *

def confirmationBox(message) -> bool:
    print(message)
    #create a yes or no box with the message given (taken from strings.py)
    return True #temporarily true, needs user input

def flipCoin(count: int = 1, stopOnTails: bool = False):
    if not stopOnTails or count == 1:
        return bool(getrandbits(1))
    else:
        headCount = 0
        while tails == False:
            coinFlip = getrandbits(1)
            if coinFlip == 0: 
                tails = True
            headCount += coinFlip
        return headCount

def chooseHero() -> int:
    index = int(input())
    return index

def askPlayer(output: str = "") -> bool: #A yes or no prompt
    if bool(input(output)): return True
    return False

def revealCard(index: int, player: int) -> None:
    print(playerHand[player][index])
    return

def shuffleGYintoDeck() -> None:
    mainDeck.extend(discardPile)
    discardPile = []
    shuffle(mainDeck)
    return