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

def chooseLeader(playerCount) -> None: #Pick your leader at the start of the game. Only used in casual
    if testingPhase:
        print("Leader Section:\n")
    for i in range(1, playerCount+1):
        leaderCurrentType[i] = Leaders[(playerLeaders[i])]["Class"]
        if testingPhase:
            print(f"Player {i}: {playerLeaders[i]}, Class: {leaderCurrentType[i]}")
    return

#For the KSE/IE leaders, asks player if they want to switch types, then switches if they say yes
def leaderTypeSwitch(activePlayer: int, playerCount) -> None:
    leader=playerLeaders[activePlayer]
    if input(f"{switchLeaderType}\n") == "y":
        leaderType = leaderCurrentType[activePlayer]
        match leader:
            case "Brutal Bow":
                #Fighter/Ranger
                if leaderType == heroClass.Fighter:
                    leaderCurrentType[activePlayer] = heroClass.Ranger
                else:
                    leaderCurrentType[activePlayer] = heroClass.Fighter
                return
            case "Mystical Maestro":
                #Wizard/Bard
                if leaderType == heroClass.Wizard:
                    leaderCurrentType[activePlayer] = heroClass.Bard
                else:
                    leaderCurrentType[activePlayer] = heroClass.Wizard
                return
            case "Veiled Raider":
                #Guardian/Thief
                if leaderType == heroClass.Guardian:
                    leaderCurrentType[activePlayer] = heroClass.Thief
                else:
                    leaderCurrentType[activePlayer] = heroClass.Guardian
                return
            case "Unstable Unicorn":
                #Copy another Leader
                if playerCount == 2:
                    if activePlayer == 1:
                        unstableUnicornTarget[activePlayer] = 2
                    else:
                        unstableUnicornTarget[activePlayer] = 1
                else:
                    unstableUnicornTarget[activePlayer] = choosePlayer()
                return
            case "Fierce Panguardian":
                #Guardian/Fighter
                if leaderType == heroClass.Guardian:
                    leaderCurrentType[activePlayer] = heroClass.Fighter
                else:
                    leaderCurrentType[activePlayer] = heroClass.Guardian
                return
            case "Illusive Trickster":
                #Wizard/Thief
                if leaderType == heroClass.Wizard:
                    leaderCurrentType[activePlayer] = heroClass.Thief
                else:
                    leaderCurrentType[activePlayer] = heroClass.Wizard
                return
            case "Rhythmic Archer":
                #Bard/Ranger
                if leaderType == heroClass.Bard:
                    leaderCurrentType[activePlayer] = heroClass.Ranger
                else:
                    leaderCurrentType[activePlayer] = heroClass.Bard
                return
    return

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

def rollDie() -> int:
    return randint(1,6)

def rollDice(player, heroRoll: bool = False, index: int = 0) -> int:
    diceRoll = randint(1,6) + randint(1,6)
    if player == activePlayer:
        diceRoll += globalModifier
    diceRoll += "Anuran Cauldron" in playerMonsters[player]
    if not heroRoll: return diceRoll
    if "Majestelk" in playerEffects[player-1]:
        response = int(input())
        match(response):
            case 0:
                diceRoll -= 5
            case 1:
                diceRoll += 5
            case _:
                diceRoll += 0
    #Items
    if heroItems[player][index] != "":
        equippedItem = heroItems[player][index]
        diceRoll += 2*(equippedItem == "Really Big Ring")
        diceRoll += 4*(equippedItem == "Even Bigger Ring")
        diceRoll -= 2*(equippedItem == "Curse of the Snake's Eyes")
        diceRoll += 2*silverLining
        if equippedItem == "Biggest Ring Ever":
            for i in range(0,3):
                index = selectFromHand(player,canCancel=True)
                if index == -1:
                    continue
                discardSelected(index,player)
                diceRoll += 2
        elif equippedItem == "Mysterious Feather":
            index = selectFromHand(player,canCancel=True)
            if index != -1:
                discardSelected(index,player)
                diceRoll += 3

    #Monsters
    diceRoll += "Dark Dragon King" in playerMonsters[player]

    #Leaders
    leaderEffect = playerLeaders[player]
    if leaderEffect == "Unstable Unicorn":
        leaderEffect = unstableUnicornTarget[player]
    global nobleShamanUsed

    match(leaderEffect):
        case "Charismatic Song":
            diceRoll += 1
        case "Piercing Howl":
            for i in range(0,len(heroItems[player])):
                diceRoll += (heroItems[player][i] != "None")
        case "Fearless Flame":
            if askPlayer():
                discardSpecific(activePlayer)
                diceRoll += 1
        
    for i in range(1,count()+1):
        if playerLeaders[i] == "Noble Shaman" and not nobleShamanUsed:
            if askPlayer():
                diceRoll -= 1
                nobleShamanUsed = True
    if testingPhase: print(f"Rolled: {diceRoll}")
    return diceRoll

def choosePlayer(playerCount: int, activePlayer: int, req: str = "") -> int:
    if playerCount == 2: 
        player = not(activePlayer - 1) + 1
        otherPlayer = player
    else:
        otherPlayer = int(input())
    match(req):
        case "hasCard": #has card in hand
            player = int(input())
            if not playerHand[activePlayer] or (not playerHand[otherPlayer] and playerCount == 2):
                choosePlayer(req = "hasCard")   
        case "hasHero":
            player = int(input())
            if not playerHeroes[activePlayer] or (not playerHeroes[otherPlayer] and playerCount == 2):
                choosePlayer(req = "hasHero")
        case "": #Non-specific, no requirements
            if playerCount == 2: 
                return player
            else:
                player = int(input())
    return player

def chooseHero() -> int:
    index = int(input())
    return index

def askPlayer(output: str = "") -> bool: #A yes or no prompt
    if bool(input(output)): return True
    return False

def revealCard(index: int, player: int) -> None:
    print(playerHand[player][index])
    return

def checkHand(cardType: int, player: int) -> None:
    for card in playerHand[player]:
        if Cards[(playerHand[player][card])]["Card Type"] == cardType:
            return True
    return False

def hasModifier(playerCount) -> list[int]:
    hasChallenge:int = []
    stagguardPlayer = -1
    for i in range(0,playerCount):
        if "Stagguard" in playerEffects[i]:
            stagguardPlayer: int = i
    for j in range(1,playerCount+1):
        if not(stagguardPlayer == -1 or j == stagguardPlayer):
            continue
        for k in range(0,len(playerHand[j])):
            if Cards[playerHand[j][k]]["Card Type"] == cardType.Modifier:
                hasChallenge.append(j)
    return hasChallenge

def hasCardEffect(effect,player) -> bool:
    for i in range(0,len(playerHand[player])):
        if Cards[playerHand[player][i]]["Effect"] == effect:
            return True
    return False

# Game Functions

def excavate(player,count,type=cardType.Any) -> None:
    matches: int = 0
    for i in range(-1,-count-1):
        print(mainDeck[i])
        if Cards[mainDeck[i]]["Card Type"] == type:
            matches += 1
    if type == cardType.Any or matches > 1: #Multiple selectable cards
        choice = int(input())
        playerHand[player].append(mainDeck[choice].pop())
    elif matches == 0: return #No cards of the right type
    else: #One card of the right type
        index = 0
        for i in range(-1,-count-1):
            if Cards[mainDeck[i]]["Card Type"] == type:
                index = i
        playerHand[player].append(mainDeck[index])
    return