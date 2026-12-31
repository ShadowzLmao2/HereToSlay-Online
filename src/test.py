lazy import secrets
from pympler import asizeof #Used to test memory usage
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
def testMemoryUsage():
    memoryTestGame = game(2)
    print(f"Memory usage of game class: {asizeof.asizeof(memoryTestGame)} bytes")
    '''
    9632 bytes before slots optimization
    6680 bytes after slots optimization
    7336 bytes after making all of the expansions into a dictionary
    '''
#if __name__ == '__main__':
    #testMemoryUsage()
#testWin() #Run testWin and dont give an input to just test the game
