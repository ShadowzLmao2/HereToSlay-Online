import sys
sys.dont_write_bytecode = True

from card_images import *
from strings import *
from config import *
from cards import *
from functions import *
from main import *
from random import randint, shuffle

def testWin():
    testGame = game(2)
    testGame.startGame()
'''  Game Order
PreGame Phase      - "PreGame Phase initialized"
    Deck Shuffle Phase - the deck name is printed and then the deck
    Leader Phase       - All players pick leaders and the leaders are printed
    Draw Phase         - Player # is printed, and then their hand, monster cards drawn are printed
Player Turn Phase  - Player # is printed and their turn is started. Currently, the turn ends right away
'''
#What you want to test (comment out all other test functions):
#print("_________________________________________________________________________________________________________________________________________________________________________________________________________________________________")

sampleList = [1,2,3,4]
sampleList.append(5)
print(sampleList)
print(sampleList.pop(-2))
#testWin() #Run testWin and dont give an input to just test the game