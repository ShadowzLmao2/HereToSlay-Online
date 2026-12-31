from strings import *
from config import *
from cards import *
from main import *
lazy import logging

reqTestGame = game(2,1,True,True,True,True,True,False,True)
reqTestGame.activePlayer = 0
'''
All Mandatory Tests
    Must be passed before pushing to main

Categories:
- Game Mechanics
- Game Wins
- Card Effects (Leader, Hero, Magic, Item, Challenge)
- Monster Effects

Other Potential Categories - Inputs, End of Turn effects
'''

#Game Mechanic Tests
'''
All Mechanic Tests
Start of Game
Start of Turn
    Randomness in coin flip, dice/die roll, and shuffle
End of Turn
Choose Leaders
Activated Hero/Leader Abilities
Leader and Hero Class (after changes)
Leader Type Switch
Unstable Unicorn (what a headache)
All dice roll modifiers
All inputs (End, Draw, Redraw, Attack, Activate Hero, Activate Leader, Play Card)
Play From Hand (Hero, Magic, Item)
Force Play Cards (Hero, Magic, Item)
Trade (Hero, Item)
Check For Modifiers and use modifier
Check Hand for a card
Pull a Card
Search Discard
Reveal Card
Look at a Player's Hand
Mill Cards
Destroy
Sacrifice (Hero, Item)
Steal (Hero, Item)
Trade Hands
Trade Leaders
Force Discard (All, Specific)
Shuffle Cards (from Field, GY)
Draw Monster Card
Win the Game (3-4 Monsters, 5-7 Classes)
Discard Hand/Specific
Spend AP
'''
#Hero Tests
def illusiveTrickster() -> bool:
    reqTestGame.playerLeaders[0] = "Illusive Trickster"
    reqTestGame.useTestDeck(["Hopper", "Hopper", "Hopper"])
    reqTestGame.playerHand[0].append("Critical Boost")
    if verboseMode: print(reqTestGame.playerHand[0])
    reqTestGame.activateLeaderAbility()
    if reqTestGame.playerHand[0][0] == "Hopper" and reqTestGame.playerHand[0][1] == "Hopper" and reqTestGame.playerHand[0][2] == "Hopper" and reqTestGame.discardPile[0] == "Critical Boost":
        print(f"\033[92m[Illusive Trickster] has succeeded\033[37m")
        return True
    print(f"\033[91m[Illusive Trickster] has failed\033[37m")
    return False

#Monster Tests
def calamityMongrel() -> bool:
    #First, check if it works at all (including if you already have a card in hand)
    reqTestGame.playerMonsters = [["Calamity Mongrel"]]
    reqTestGame.useTestDeck(["Hopper", "Hopper", "Challenge"])
    reqTestGame.drawCard(0)
    reqTestGame.playerHand[0] = ["Hopper"]
    if not (reqTestGame.playerHand[0] == ["Hopper", "Hopper", "Hopper"] and reqTestGame.discardPile[0] == "Challenge"):
        print(f"\033[91m[Calamity Mongrel] has failed - 1\033[37m")
        return False

    #Reset the test
    reqTestGame.playerHand[0] = []
    reqTestGame.discardPile = []

    #Second, check if you draw a second challenge
    reqTestGame.playerMonsters = [["Calamity Mongrel"]]
    reqTestGame.useTestDeck(["Hopper", "Hopper", "Challenge", "Hopper", "Challenge"])
    reqTestGame.drawCard(0)
    if not (reqTestGame.playerHand[0][0] == "Hopper" and reqTestGame.playerHand[0][1] == "Hopper" and reqTestGame.playerHand[0][2] == "Hopper" 
            and reqTestGame.discardPile[0] == "Challenge" and reqTestGame.discardPile[1] == "Challenge"):
        print(f"\033[91m[Calamity Mongrel] has failed - 2\033[37m")
        return False
    
    #Reset the test
    reqTestGame.playerHand[0] = []
    reqTestGame.discardPile = []

    #Third, check if you draw two challenges
    reqTestGame.playerMonsters = [["Calamity Mongrel"]]
    reqTestGame.useTestDeck(["Hopper", "Hopper", "Hopper", "Challenge", "Challenge"])
    reqTestGame.drawCard(0)
    if not (reqTestGame.playerHand[0][0] == "Hopper" and reqTestGame.playerHand[0][1] == "Hopper" and reqTestGame.playerHand[0][2] == "Hopper" 
            and reqTestGame.discardPile[0] == "Challenge" and reqTestGame.discardPile[1] == "Challenge"):
        print(f"\033[91m[Calamity Mongrel] has failed - 3\033[37m")
        return False
    print(f"\033[92m[Calamity Mongrel] has succeeded\033[37m")
    return True

def resetTests():
    reqTestGame.playerHand[0].clear()
    reqTestGame.discardPile.clear()
    return

#Test Runner
def runAllTests():# -> tuple[bool, str]:
    
    reqTestGame.passingTests = True
    print(f"\033[37m \nTests Started\n")
    allTestsPassed: bool = True
    count = 2
    allTestResults = 0


    #Leaders
    allTestResults += int(illusiveTrickster())
    resetTests()

    #Monsters
    allTestResults += int(calamityMongrel())
    resetTests()


    print("")
    if allTestResults < count:
        allTestsPassed = False
        print("\033[91mNot all tests have passed")
    else:
        print(f"\033[92mAll tests have passed")

    #for i in range(0,100):
        #if not ...
            #allTestsPassed = False
            #whichFailed.append()
        #pass

    # if not allTestsPassed: 
    #     color = '\033[91m'
    # else: color = '\033[92m'
    print(f"\033[37mTests Finished\n")
    return #allTestsPassed, color


if __name__ == "__main__":
    logging.basicConfig(filename='debug_logs.log', encoding='utf-8', level=logging.DEBUG,
                        format='%(levelName)s: %(message)s (Line: %(lineno)d [%(filename)s])',
                        filemode='w' #Write-only, it rewrites the entire log instead of appending
                        )
    #result, color = 
    runAllTests()
    #print(f"{color}{result}")