import sys
sys.dont_write_bytecode = True

from card_images import *
from strings import *
from config import *
from cards import *
from functions import *
from main import *
from random import randint, shuffle

'''
NOTE: Since I moved turned all of the functions into class functions, none of the following tests actually work.
Also, this file is not going to be used for testing after I make all of the tests in pass_tests.py.
This file, afterall, was originally intended for me to test functions quickly to see if they work the way I wanted them to.
'''

#ranked = True

def testPullCard() -> None:
    playerHand[2].append("Bear Claw")
    print(f"Initial Hands: {playerHand[1]}, {playerHand[2]}")
    correctPullType = pullCard(2,heroClass.Fighter)
    print(f"Final Hands: {playerHand[1]}, {playerHand[2]}")
    print(f"Was it a fighter? {correctPullType}")
    return

def testLeaderTypeSwap() -> None:
    global playerCount
    playerCount = 3
    playerLeaders[1] = "Brutal Bow"       #Leader that can switch types
    playerLeaders[2] = "Charismatic Song" #Leader that can't
    playerLeaders[3] = "Unstable Unicorn" #Unicorn Effect

    startGame()
    #leaderTypeSwitch("Brutal Bow")
    return

def testBanlist() -> None:
    for i in range(0,len(rankedMonsterBanlist)):
        monsterDeck.remove(rankedMonsterBanlist[i])
    return

def checkCardsInHand() -> None:
    #If the hand is empty
    if not playerHand[1]:
        print("Empty")

    playerHand[1].append("Mirroryu")
    playerHand[1].append("Luut")
    #Random index in hand
    index = randint(0,len(playerHand[1])-1)
    print(f"Random index: {index}")
    print(f"Hand Size: {len(playerHand[1])}")
    #print(f"Card: {playerHand[1]}")
    return

def printAllHeroes():
    for i, key in enumerate(Cards):
        if Cards[list(Cards)[i]]["Card Type"] == cardType.Hero:
            print(f"\"{key}\"")
    return

def discardHandTest():
    playerHand[1].append("Mirroryu")
    playerHand[1].append("Extraga")
    print(f"Before: {playerHand[1]}")
    discardHand()
    print(f"After: {playerHand[1]}")
    print(f"Discard Pile: {discardPile}")
    return

def testAttackReqCheck():
    test: str = input()
    monster: str = ""
    if test == "Hero Count":
        monster = "Chitin Scourge"
    elif test == "Class Req":
        monster = "Malamammoth"
        playerHeroes[1].append("Mirroryu")
        playerHeroes[1].append("Extraga")

    checkAtkRequirements(monster)
    return

def monsterDeckPopTest():
    #shuffle(monsterDeck)
    print(monsterDeck)
    monsterField[0] = monsterDeck.pop()
    monsterField[1] = monsterDeck.pop()
    monsterField[2] = monsterDeck.pop()
    print(monsterField)
    print(playerMonsters)
    for index in range(0,3):
        print(f"Round: {index+1}")
        playerMonsters[0].append(monsterField[index])
        monsterField[index] = monsterDeck.pop()
        print(f"Monster {index+1}: {playerMonsters[0]}")
        #print(f"Monsters: {monsterField}")
    print(playerMonsters)
    return

def testWin() -> None:
    #print(testCommands)
    test: str = input("What are you testing: ")
    match test:
        case "Class":
            playerHeroes[1].append("Lucky Bucky")
            playerHeroes[1].append("Bad Axe")
            playerHeroes[1].append("Calming Voice")
            playerHeroes[1].append("Hook")
            playerHeroes[1].append("Shurikitty")
            playerHeroes[1].append("Bun Bun")
            startGame(test="testWin Class")
            return
        case "Monster":
            return
        case _:
            startGame(test)
    return

def modifierTest() -> None:
    global playerCount
    playerCount = 3
    playerHand[1].append("+4 Modifier")
    playerHand[2].append("+3/-1 Modifier")
    playerHand[3].append("Mirroryu")
    mod = modifier()
    print(f"Modifier: {mod}")
    return

def addFromDiscardTest() -> None: #Yeah, I deleted the function and put it into BearyWise's effect
    discardPile.append("Mirroryu")
    discardPile.append("Extraga")
    discardPile.append("Lucky Bucky")
    discardPile.append("Bad Axe")
    print(f"Discard Pile: {discardPile}")
    #addFromDiscard(4,1)
    return

def drawTests() -> None:
    mainDeck.append("Challenge")
    mainDeck.append("Extraga")
    playerMonsters[1].append("Calamity Mongrel")
    playerHand[1].append("Bun Bun")
    for i in range(1,2):
        print(playerHand[i])
    drawCard(2,1)
    return

def otherPlayerEffects():
    activePlayer.increment()
    drawCard(player=2)
    print(f"Player {activePlayer.current()}: {playerHand[activePlayer.current()]}")
    return

def activePlayerTest():
    playerHand[1] = ["Player 1"]
    playerHand[2] = ["Player 2"]
    activePlayer = activePlayerClass(2)
    activePlayer.increment()
    activePlayer.increment()
    print(playerHand[activePlayer.current()])
    return


'''  Game Order
PreGame Phase      - "PreGame Phase initialized"
    Deck Shuffle Phase - the deck name is printed and then the deck
    Leader Phase       - All players pick leaders and the leaders are printed
    Draw Phase         - Player # is printed, and then their hand, monster cards drawn are printed
Player Turn Phase  - Player # is printed and their turn is started. Currently, the turn ends right away
'''
#What you want to test (comment out all other test functions):
#print("_________________________________________________________________________________________________________________________________________________________________________________________________________________________________")
#drawTests()
# modifierTest()
#testAttackReqCheck()
#addFromDiscardTest()
#discardHandTest()
#printAllHeroes()
#testPullCard()
#checkCardsInHand()
#testLeaderTypeSwap()
#monsterDeckPopTest()
#otherPlayerEffects()
#activePlayerTest()
testWin() #Run testWin and dont give an input to just test the game