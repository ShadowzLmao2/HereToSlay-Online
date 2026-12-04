import sys
sys.dont_write_bytecode = True

from config import *
from cards import *
from active_player import *
from functions import *
from strings import *
#lazy import tutorial
# lazy import functions
# lazy import strings

# from setuptools import setup
# from Cython.Build import cythonize

from random import randint, shuffle
#from enum import Enum

class game():
    def __init__(self, playerCount: int, ranked: bool = False, gamemode: int = 1, running: bool = True):
        self.playerCount = playerCount
        self.turnCount = 1
        self.winCountReq = updateDecks() #removes banend cards
        self.gamemode = gamemode #1 is FFA, 2 is 2v2, ranked is a boolean
        self.activePlayer = 1
        self.ranked = ranked
        self.running = running
        self.heroAbilityUsed: bool = []
        self.leaderAbilityUsed = False
        #Card Effects
        self.silverLining = False
        self.panguardian = False
        self.muscipulaRex = False
        self.bardBanner = False
        self.nobleShamanUsed = False
        self.canModify = False
        self.activatedBanner = False
        self.hunterBanner = False
        self.dragalterModifier = [0,0]
        self.globalModifier = 0
        self.AP = 3

    def incrementPlayer(self):
        if self.activePlayer == self.playerCount:
            self.activePlayer = 1
        else:
            self.activePlayer += 1

    def startGame(self):
        if testingPhase:
            print("PreGame Phase started\n")

        if self.ranked:
            shuffle(p1Deck)
            shuffle(p2Deck)
            #Determines who goes first. Flips a coin for which player
            if not flipCoin(): self.incrementPlayer()
        else:      
            shuffle(mainDeck)
            if testingPhase:
                print(f"Main Deck: {mainDeck}")
            chooseLeader(self.playerCount)
        #Everything regarding the monster deck. Banned cards in ranked are already removed
        if testingPhase:
            print("\nMonster Deck:")
        shuffle(monsterDeck)
        drawMonsterCard(3)
        for player in range(1,self.playerCount+1,1):
            drawCard(player,5)

    def runGame(self):
        while self.running:
            self.main()

    #Is the main game loop. When the game ends, it returns to startGame which then ends
    def main(self) -> None:
        while not self.gameEnded:
            #Start of Turn
            if testingPhase:
                print(f"Player {self.activePlayer} turn started")
            self.heroAbilityUsed = []
            for i in range(0,len(playerHeroes[self.activePlayer])):
                self.heroAbilityUsed.append(False)
            self.startTurn() 
            self.chooseAction() #Waits for input

            #End of Turn
            if testingPhase:
                print(f"Player {self.activePlayer} End Phase started")
            if str(input()) == "end":
                endGame("Test",1)
            if not playerHand[self.activePlayer]:
                if "Clawed Nightmare" in playerMonsters[self.activePlayer]:
                    first = int(input())
                    second = int(input())
                    pullCard(first)
                    pullCard(second)
                if "Goretelodont" in playerMonsters[self.activePlayer]:
                    if askPlayer():
                        drawCard(self.activePlayer,3)
                if "Scavenger Griffin" in playerMonsters[self.activePlayer]:
                    stealHero(self.activePlayer,choosePlayer(self.playerCount, self.activePlayer))
            self.silverLining, self.panguardian, self.nobleShamanUsed, self.canModify, self.activatedBanner = False
            #All of this code (in the End of Turn section) MUST NOT cause anything to happen visually. It must run quickly before the game ends (if it does)
            #repeats while there is no winner    


    #All the "Standby Phase" Stuff
    def startTurn(self) -> None:
        self.turnCount += 1
        self.globalModifier = 0
        playerEffects[self.activePlayer-1] = []
        self.incrementPlayer()
        self.leaderAbilityUsed = False
        self.AP = 3
        if "Mega Slime" in playerMonsters[self.activePlayer]: AP += 1
        if testingPhase:
            print("Turn Number:", self.turnCount)
            #if turnCount > 1:
                #print(f"Start of turn effect: {playerLeaders[self.activePlayer]["Start of Turn"]}")
        if (Leaders[playerLeaders[self.activePlayer]]["Start of Turn"] and self.turnCount != 0): #Only for the KickStarter leaders and Individual Exclusive leaders
            leaderTypeSwitch(self.activePlayer,self.playerCount)
            if testingPhase:
                print(f"{playerLeaders[self.activePlayer]}: {leaderCurrentType[self.activePlayer]}")
        for hero in range(0,len(playerHeroes[self.activePlayer])): #setup stuff, to make it easier
            if len(self.heroAbilityUsed) <= hero: self.heroAbilityUsed.append(False)
            else: self.heroAbilityUsed[hero] = False

    def endGame(self):
        self.gameEnded = True

    def chooseAction(self) -> None:
        global AP
        print(f"Active Player: {self.activePlayer}")
        while AP > 0 and not self.isGameDone():
            print(playerHand[self.activePlayer])
            action: str = input("Do:")
            match(action):
                case "end":
                    self.AP = 0
                    return
                case "draw":
                    draw(self.activePlayer)
                case "redraw":
                    discardDraw()
                case "atk":
                    attack()
                case "leader":
                    activateLeaderAbility()
                case "play":
                    index: int = int(input())
                    index -= 1
                    self.playFromHand(index, Cards[playerHand[self.activePlayer][index]]["Card Type"])
                case "dt":
                    index: int = int(input())
                    index -= 1
                    print(Cards[playerHand[self.activePlayer][index]]["Description"])
                case "field":
                    print(f"Heroes: {playerHeroes[self.activePlayer]}")
                    print(f"Items: {heroItems[self.activePlayer]}")
                case "gy":
                    print(discardPile)
                case "monster":
                    print(monsterField)
                case "stop":
                    self.endGame()
                    return

    def playFromHand(self, card: int, cardType: int) -> None:
        print(f"Active: {self.activePlayer}")
        match(cardType):
            case cardType.Hero:
                playHero(card,self.activePlayer)
            case cardType.Magic:
                target = int(input(targetStr))
                playMagic(card,target)
            case cardType.Item:
                target = int(input(targetStr))
                index = int(input())
                playItem(index, playerHand[self.activePlayer][card],target)
        if testingPhase:
            print(playerHand[self.activePlayer])

    def activateLeaderAbility(self) -> None:
        leader=playerLeaders[self.activePlayer]
        #Sets the Unicorn's ability to whatever it copied at the start of the turn
        if leader == "Unstable Unicorn":
            leader = playerLeaders[(unstableUnicornTarget[self.activePlayer])]

        #Checks if it can be activated, pulls index of target leader so UU works
        if AP < Leaders[leader]["AP Cost"]:
            print("No AP left")
        elif not Leaders[leader]["Activatable"] or self.leaderAbilityUsed:
            print("Unable to use ability")
        else:
            match leader:
                case "Shadow Claw":
                    target = choosePlayer(self.playerCount, self.activePlayer)
                    #Need to get a target in the hand. will do rand for now
                    pullCard(target, cardType.Any, 0)
                    reduceAP()
                    self.leaderAbilityUsed = True
                case "Gnawing Dread":
                    index = searchDiscard()
                    reduceAP(2)
                    playerHand[self.activePlayer].append(discardPile.pop(index))
                    self.leaderAbilityUsed = True
                case "Illusive Trickster":
                    if checkHand(cardType.Magic, self.activePlayer):
                        discardSpecific(self.activePlayer,cardType.Magic,1)
                        drawCard(self.activePlayer,3)
                        self.leaderAbilityUsed = True

    def activateBanner(self):
        banner = playerBanners[self.activePlayer]
        if not self.activatedBanner:
            match(banner):
                case "Bard Banner":
                    discardSpecific(self.activePlayer)
                    activateHeroAbility(int(input()),bardBanner=True)
                case "Berserker Banner":
                    discardSpecific(self.activePlayer,count=3)
                    attack(True)
                case "Druid Banner":
                    discardSpecific(self.activePlayer,count=2)
                    drawCard(self.activePlayer,2)
                case "Fighter Banner":
                    discardSpecific(self.activePlayer,count=2)
                    destroy(chooseHero(),chooseHero(),choosePlayer(self.playerCount, self.activePlayer))
                case "Guardian Banner":
                    discardSpecific(self.activePlayer)
                    searchDiscard(cardType.Modifier)
                case "Necromancer":
                    discardSpecific(self.activePlayer,count=2)
                    searchDiscard(cardType.Hero)
                    playHero(-1,self.activePlayer,False)
                case "Ranger Banner":
                    drawCard(self.activePlayer)
                case "Thief Banner":
                    discardSpecific(self.activePlayer,count=3)
                    stealHero(playerTarget = choosePlayer(self.playerCount, self.activePlayer))
                case "Warrior Banner":
                    discardSpecific(self.activePlayer)
                    index = int(input())
                    playItem(index,playerHand[self.activePlayer][index],self.activePlayer)
                case "Wizard Banner":
                    discardSpecific(self.activePlayer)
                    index = int(input())
                    playItem(index,playerHand[self.activePlayer][index],self.activePlayer)
            self.activatedBanner = True
    
    def playCards(target,count: int = 1,type=cardType.Any) -> None: #When you are forced to (aka given the option)
        index = int(input())
        for i in range(0,count):
            match(type):
                case cardType.Hero:
                    playHero(index, target)
                case cardType.Magic:
                    playMagic(index, target)
                case cardType.Item:
                    playItem(index, target)
    
    def drawMonsterCard(count: int = 1) -> None:
        for i in range(2,2-count,-1):
            monsterField[i] = monsterDeck.pop()

    def trade(index: int, target: int, selfTarget: int, active: int) -> None:
        #Swap the heroes
        playerHeroes[target][index],playerHeroes[localGame.activePlayer][selfTarget] = playerHeroes[localGame.activePlayer][selfTarget],playerHeroes[target][index]
        #Swap the items
        heroItems[target][index],heroItems[localGame.activePlayer][selfTarget] = heroItems[localGame.activePlayer][selfTarget],heroItems[target][index]

def activateHeroAbility(player, index: int, summoned: bool = False) -> None:
    global AP, silverLining, panguardian, heroAbilityUsed
    if heroAbilityUsed[index] and not heroItems[player][index] == "Bottomless Bag" and not localGame.bardBanner:
        if testingPhase:
            print("Ability already activated this turn")
        return
    if heroItems[player][index] == "Sealing Key":
        return
    if (AP < 1 or (AP < 2 and heroItems[player][index] == "Soulbound Grimoire")) and not summoned:
        print("No AP")
        return
    if not summoned:
        if heroItems[player][index] == "Soulbound Grimoire":
            reduceAP()
        reduceAP()
    diceRoll = rollDice(player,True,index) #includes item buffs
    index = len(playerHeroes[localGame.activePlayer])-1
    #card = playerHeroes[localGame.activePlayer][index]
    #print(f"Required: {Cards[card]["Effect Roll"]}")
    if not panguardian:
        diceRoll += modifier()
    if heroItems[player][index] == "Goblet of Caffeination" and diceRoll < Cards[playerHeroes[player][index]]["Effect Roll"]: 
        if askPlayer():
            discardPile.append(heroItems[player][index])
            heroItems[player][index] = ""
            diceRoll = rollDice(player,True,index)
            if not panguardian:
                diceRoll += modifier()
    print(playerHeroes[player][index])
    if diceRoll >= Cards[playerHeroes[player][index]]["Effect Roll"]:
        if not localGame.bardBanner:
            heroAbilityUsed[index] = True
        #Leaders
        if playerLeaders[player] == "Veiled Raider" and diceRoll >= 12:
            stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
        #Monsters
        if "Arctic Aries" in playerMonsters[player]:
            drawCard(player=player)
        #Items
        if heroItems[player][index] == "Suspiciously Shiny Coin":
            discardSpecific(player)
        useHeroAbility(playerHeroes[player][index],player)
    elif heroItems[player][index] != "": #If it has an item, run the item checks
        #Items
        if heroItems[player][index] == "Particularly Rusty Coin":
            drawCard(player,1)
        elif heroItems[player][index] == "Temporal Hourglass":
            AP += 1
        elif heroItems[player][index] == "Silver Lining":
            silverLining = True
        elif heroItems[player][index] == "Dragon's Bile":
            sacrifice(target=player)
    #Leaders
    if playerLeaders[player] == "Mystical Maestro" and diceRoll <= 4:
        drawCard(player=player)
    if "Reef Ripper" in playerMonsters[player] and diceRoll < Cards[playerHeroes[player][index]]["Effect Roll"]:
        drawCard(player=player)
    #TODO Here to Sleigh: Freshly Sharpened Skates / Milk and Cookies
    return

def useHeroAbility(hero) -> None:
    global playerEffects, globalModifier, AP, canModify, dragalterModifier
    match Cards[hero]["Effect"]:
        case cardEffect.BadAxe:
            index = chooseHero()
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            destroy(index, target, player)
        case cardEffect.PullCard:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            if pullCard(target,cardType.Any,0):
                pullCard(target,cardType.Any,0)
        case cardEffect.BearyWise:
            allPlayersDiscard(hitSelf = False)
            for i in range(count-1,-1,-1):
                print(discardPile[i])
            index = int(input())
            playerHand[player].append(discardPile.pop(-index))
        case cardEffect.ForceDiscard:
            discardSpecific(count=2,target=choosePlayer(localGame.playerCount, localGame.activePlayer),canCancel=False)
        case cardEffect.PanChucks:
            drawCard(player,2)
            firstDraw = playerHand[player][-2]
            secondDraw = playerHand[player][-1]
            if testingPhase:
                print(f"Drew {firstDraw} and {secondDraw}")
            if Cards[firstDraw]["Effect"] == cardEffect.Challenge:
                revealCard(-2,player)
                destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player)
            elif Cards[secondDraw]["Effect"] == cardEffect.Challenge:
                revealCard(-1,player)
                destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player)
        case cardEffect.QiBear:
            count = int(input())
            for i in range(0,count):
                count = discardSpecific(localGame.activePlayer,canCancel=True)
            for i in range(0,count):
                destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player)
            #discard up to 3, pop hero for each
        case cardEffect.ToughTeddy:
            #Every player owning a fighter discards
            hasFighter = False
            for player in range(1,localGame.count()+1):
                if player == localGame.activePlayer:
                    continue
                for j in range(0,len(playerHeroes[player])):
                    if Cards[playerHeroes[player][j]]["Class"] == heroClass.Fighter:
                        hasFighter = True
                        continue
                if hasFighter:
                    discardSpecific(target=player)
        case cardEffect.DodgyDealer:
            target = int(input(targetStr))
            tradeHands(localGame.activePlayer,targetTwo=target)
        case cardEffect.FuzzyCheeks:
            drawCard(localGame.activePlayer)
            localGame.playCards(player,type = cardType.Hero)
        case cardEffect.GreedyCheeks:
            return
        case cardEffect.LuckyBucky:
            if pullCard(choosePlayer(localGame.playerCount, localGame.activePlayer),cardType.Hero):
                if askPlayer():
                    playHero(-1,player,False)
        case cardEffect.MellowDee:
            drawCard(localGame.activePlayer)
            if Cards[playerHand[localGame.activePlayer][-1]]["Card Type"] == cardType.Hero:
                if askPlayer():
                    playHero(-1,player,False)
        case cardEffect.TipsyTootie:
            index = int(input())
            selfIndex = int(input())
            localGame.trade(index, choosePlayer(localGame.playerCount, localGame.activePlayer), selfIndex, localGame.activePlayer)
        case cardEffect.CalmingVoice:
            playerEffects[localGame.activePlayer-1].append("Calming Voice")
        case cardEffect.HolyCurselifter:
            index = int(input())
            playerHand[player].append(heroItems[player][index])
            heroItems[player][index] = ""
        case cardEffect.IronResolve:
            playerEffects[localGame.activePlayer-1].append("Iron Resolve")
        case cardEffect.MightyBlade:
            playerEffects[localGame.activePlayer-1].append("Mighty Blade")
        case cardEffect.VibrantGlow:
            globalModifier += 5
        case cardEffect.WiseShield:
            globalModifier += 3
        case cardEffect.Bullseye:
            excavate(player,3)
        case cardEffect.Hook:
            localGame.playCards(player,1,cardType.Item)
            drawCard(player=player)
            return
        case cardEffect.QuickDraw:
            drawCard(player,2)
            indices = []
            if Cards[playerHand[player][-1]]["Card Type"] == cardType.Item:
                indices.append(-1)
            if Cards[playerHand[player][-2]]["Card Type"] == cardType.Item:
                indices.append(-2)
            finalIndex = int(input())
            playItem(finalIndex, playerHand[player][finalIndex],player)
            return
        case cardEffect.SeriousGrey:
            destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player)
            drawCard(player=player)
        case cardEffect.SharpFox:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            for i in range(0,len(playerHand[target])):
                print(playerHand[target][i]) #Reveal
        case cardEffect.Wildshot:
            drawCard(player,3)
            discardSpecific(count=1,target=choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.WilyRed:
            count = 7 - len(playerHand[player])
            drawCard(player,count)
        case cardEffect.Meowzio:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            pullCard(target)
            stealHero(player,target)
        case cardEffect.PlunderingPuma:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            pullCard(target)
            pullCard(target)
            drawCard(player=target)
        case cardEffect.Shurikitty:
            destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player, True)
        case cardEffect.SilentShadow:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            for i in range(0,len(playerHand[target])):
                print(playerHand[target][i]) #Reveal
            index = int(input())
            playerHand[player].append(playerHand[target].pop(index))
        case cardEffect.SlipperyPaws:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            pullCard(target)
            pullCard(target)
            discardSpecific(target=player)
        case cardEffect.SmoothMimimeow:
            for i in range(1,localGame.count()+1):
                if i == player:
                    continue
                if playerHand[i]: #Has 1+ cards in hand
                    for j in range(0,len(playerHeroes[i])):
                        if Cards[playerHeroes[i][j]]["Class"] == heroClass.Thief:
                            hasThief = True
                            continue
                    if hasThief:
                        pullCard(i)
        case cardEffect.BunBun:
            searchDiscard(player,cardType.Magic)
        case cardEffect.Fluffy:
            destroy(chooseHero(),chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.Hopper:
            sacrifice(choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.Snowball:
            drawCard(player)
            if playerHand[player][-1] == cardType.Magic:
                if askPlayer():
                    playMagic(-1,player)
                    drawCard(player)
        case cardEffect.Spooky:
            for i in range(1,localGame.count()+1):
                if i == player:
                    continue
                if playerHeroes[i]:
                    sacrifice(i)             
        case cardEffect.Whiskers:
            stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
            destroy(chooseHero(),chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.Wiggles:
            hasHero = False
            for i in range(1,localGame.count()+1):
                if len(playerHeroes[i]) > 0:
                    hasHero = True
                    continue
            if not hasHero: return
            stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
            activateHeroAbility(len(playerHeroes[i])-1,player=player)
        case cardEffect.BigBuckley:
            attack(True)
        case cardEffect.BuckOmens:
            target = int(input())
            for i in range(0,len(playerHand[target])):
                print(playerHand[target][i])
            index = int(input())
            playerHand[player].append(playerHand[target].pop(index))
            playHero(-1,player,False)
        case cardEffect.DoeFallow:
            sacrifice(player)
            count = 7-len(playerHand[player])
            drawCard(player,count)
        case cardEffect.Maegisty:
            playerEffects[player-1].append("Maegisty")
        case cardEffect.MagusMoose:
            searchDiscard(player, cardType.Hero)
            if askPlayer():
                playHero(-1,player,False)
        case cardEffect.Majestelk:
            sacrifice(player)
            playerEffects[player-1].append("Majestelk")
        case cardEffect.Stagguard:
            playerEffects[player-1].append("Stagguard")
        case cardEffect.BlindingBlade:
            target = int(input())
            for i in range(0,len(heroItems[target])):
                playerHand[target].append(heroItems[target].pop(i))
        case cardEffect.CriticalFang:
            playerEffects[player-1].append("Critical Fang")
        case cardEffect.HardenedHunter:
            count = 0
            for i in range(1,localGame.count()+1):
                if i == player:
                    continue
                count += len(playerMonsters[i])
            drawCard(player,count)
        case cardEffect.LootingLupo:
            drawCard(player,len(heroItems[player]))
        case cardEffect.SilentShield:
            playerEffects[player-1].append("Silent Shield")
        case cardEffect.TenaciousTimber:
            for i in range(0,len(playerMonsters[player])):
                stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.WolfgangPack:
            globalModifier += len(playerHeroes[player]) - 1
        case cardEffect.Annihilator:
            searchDiscard(player, cardType.Challenge)
        case cardEffect.BrawlingSpirit:
            for i in range(1,localGame.count()+1):
                if len(playerHeroes[i]) > 2:
                    sacrifice(i)
        case cardEffect.GruesomeGladiator:
            for i in range(1,localGame.count()+1):
                if i == player:
                    continue
                pullCard(i,revealHand=True)
        case cardEffect.Meowntain:
            sacrifice(player)
            globalModifier += 5
        case cardEffect.RabidBeast:
            count = int(input())
            if count > len(playerHeroes[player]): count = len(playerHeroes[player])
            for i in range(0,count):
                sacrifice(player)
                destroy(chooseHero(),chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.RoaryalGuard:
            chosenClass = int(input())
            for i in range(1,localGame.count()+1):
                for j in range(0,len(playerHeroes[i])):
                    if Cards[playerHeroes[i][j]]["Class"] == chosenClass:
                        playerHand[i].append(playerHeroes[i].pop(j))
                        discardPile.append(heroItems[i].pop(j))
        case cardEffect.ViciousWildcat:
            index = int(input())
            playerMonsters[player].append(monsterField.pop(index))
            localGame.AP = 0
        case cardEffect.UnbridledFury:
            heroDestroyed = destroy(chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer),player)
            if Cards[heroDestroyed]["Class"] == heroClass.Berserker:
                AP += 1
        case cardEffect.BarkHexer:
            allPlayersDiscard(True)
            allPlayersDiscard(False)
        case cardEffect.BeholdenRetriever:
            sacrifice(player)
            searchDiscard(player,cardType.Item,cardType.Hero)
        case cardEffect.BoneCollector:
            index = int(input())
            discardPile.append(heroItems[player].pop(index))
            searchDiscard(player, cardType.Hero)
            playHero(-1,player,False)
        case cardEffect.BostonTerror:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            if bool(input()):
                pullCard(target)
            else:
                searchDiscard(player)
                searchDiscard(player)
        case cardEffect.GrimPupper:
            for i in range(1,localGame.count()+1):
                sacrifice(i)
        case cardEffect.HollowHusk:
            pullCard(choosePlayer(localGame.playerCount, localGame.activePlayer),cardType.Magic,True)
            if bool(input()):
                playMagic(-1,player)
        case cardEffect.PerfectVessel:
            index = playerHeroes[player].index("Perfect Vessel")
            discardPile.append(playerHeroes[player][index])
            stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.ShadowSaint:
            discardSpecific(cardType.Modifier,target=player)
            canModify = False
        case cardEffect.Dragalter:
            discardSpecific(player,cardType.Modifier)
            playerEffects[player-1].append("Dragalter")
            dragalterModifier = [Cards[discardPile[-1]]["Negative Effect"],Cards[discardPile[-1]]["Positive Effect"]]
        case cardEffect.Dystortivern:
            target = int(input())
            playerLeaders[player],playerLeaders[target] = playerLeaders[target],playerLeaders[player]
        case cardEffect.Extraga:
            for i in range(1,localGame.count()+1):
                for j in range(0,len(playerHeroes[i])):
                    if Cards[playerHeroes[i][j]]["Class"] == heroClass.Sorcerer:
                        playerHand[i].append(playerHeroes[i].pop(j))
                        discardPile.append(heroItems[i].pop(j))
        case cardEffect.Luut:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            index = chooseHero()
            destination = chooseHero()
            heroItems[player][destination],heroItems[target][index] = heroItems[target][index],""
        case cardEffect.Mirroryu:
            index = int(input())
            useHeroAbility(player=player,hero=playerHeroes[player][index])
        case cardEffect.Oracon:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            if pullCard(target,cardType.Modifier):
                sacrifice(target)
        case cardEffect.Renovern:
            searchDiscard(player, cardType.Item)
            playItem(-1,playerHand[player][-1],player)
        case cardEffect.Shamanaga:
            searchDiscard(player, cardType.Hero)
            playHero(-1,player,False)
            sacrificeSpecific(player)
        case cardEffect.Smok:
            drawCard(player,2)
            if Cards[playerHand[player][-1]]["Card Type"] == cardType.Magic or Cards[playerHand[player][-2]]["Card Type"] == cardType.Magic:
                AP += 1
        case cardEffect.Bearserker:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            discardHand(target)
            drawCard(target,3)
        case cardEffect.ComplexIllusion:
            drawCard(player,2)
            if Cards[playerHand[player][-1]]["Card Type"] == cardType.Modifier or Cards[playerHand[player][-2]]["Card Type"] == cardType.Modifier:
                AP += 1 #Reveal Card
        case cardEffect.Enchantler:
            count = int(input())
            if count > len(playerHand[player]): count = len(playerHand[player])
            discardSpecific(count=count,target=player)
            globalModifier += 2*count
        case cardEffect.Hamlet:
            for i in range(1,localGame.count()+1):
                for j in range(0,len(playerHeroes[i])):
                    if playerHeroes[i][j] == "Hamlet" and i == player:
                        continue
                    if Cards[playerHeroes[i][j]]["Class"] == heroClass.Bard:
                        playerHand[i].append(playerHeroes[i][j])
        case cardEffect.Hoodwink:
            target = choosePlayer(localGame.playerCount, localGame.activePlayer)
            index = chooseHero()
            secondTarget = choosePlayer(localGame.playerCount, localGame.activePlayer)
            secondIndex = chooseHero()
            heroItems[target][index],heroItems[secondTarget][secondIndex] = heroItems[secondTarget][secondIndex],heroItems[target][index]
        case cardEffect.PurringBandit:
            for i in range(1,localGame.count()+1):
                if i == player:
                    continue
                if len(playerHand[i]) > len(playerHand[player]):
                    pullCard(i)
        case cardEffect.NimbleGray:
            playerEffects[player-1].append("Nimble Gray")
        case cardEffect.Mimi:
            useHeroAbility(Cards[choosePlayer(localGame.playerCount, localGame.activePlayer)][chooseHero()])
        case cardEffect.GiftBearer:
            return
        case cardEffect.SantaClaws:
            return
        case cardEffect.ChristmasCarol:
            return
        case cardEffect.LilDrummerBard:
            return
        case cardEffect.ShinyNose:
            return
        case cardEffect.SnowSlinger:
            return
        case cardEffect.Prancer:
            return
        case cardEffect.ShootingStar:
            return
        case cardEffect.FireplaceFugitive:
            return
        case cardEffect.GiftBagBandit:
            return
        case cardEffect.Evergreen:
            return
        case cardEffect.HollyJolly:
            return
        case cardEffect.Draw2: #Peanut
            drawCard(player,2)
        case cardEffect.SearchDiscard:
            searchDiscard(player, Cards[hero]["Search Target"])
        case cardEffect.StealHero:
            stealHero(player,choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.PullAndPlay:
            pullCard(choosePlayer(localGame.playerCount, localGame.activePlayer),True,Cards[hero]["Search Target"])
        case cardEffect.Play2:
            playCards(localGame.activePlayer,2,type=Cards[hero]["Search Target"])
    return

def playMagic(index,target: int) -> None: #Play a magic card from your hand. Target is who it's used on
    global AP 
    discardPile.append(playerHand[target].pop(index))
    match(Cards[playerHand[target][index]]["Effect"]):
        case cardEffect.CallToTheFallen:
            searchDiscard(target,cardType.Hero)
        case cardEffect.CriticalBoost:
            drawCard(player,3)
            discardSpecific(target)
        case cardEffect.DestructiveSpell:
            discardSpecific(target)
            destroy(chooseHero(),chooseHero(),choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.EnchantedSpell:
            global globalModifier
            globalModifier += 2
        case cardEffect.EntanglingTrap:
            discardSpecific(target,count=2)
            stealHero(target,choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.ForcedExchange:
            selfIndex = int(input())
            target = int(input(targetStr))
            localGame.trade(index,choosePlayer(localGame.playerCount, localGame.activePlayer),selfIndex, localGame.activePlayer)
            return
        case cardEffect.WindsOfChange:
            for i in range(1,localGame.count()+1):
                for i in range(0,len(heroItems[i])):
                    playerHand[i].append(heroItems[i].pop())
        case cardEffect.BeastCall:
            monsterDeck.insert(0,monsterField[0])
            monsterDeck.insert(0,monsterField[1])
            monsterDeck.insert(0,monsterField[2])
            monsterField[0] = monsterDeck.pop()
            monsterField[1] = monsterDeck.pop()
            monsterField[2] = monsterDeck.pop()
            AP += 1
        case cardEffect.RapidRefresh:
            discardHand(target)
            drawCard(target,4)
        case cardEffect.LightningLabrys:
            count = int(input())
            if count > len(playerHand[localGame.activePlayer]):
                count = len(playerHand[localGame.activePlayer])
            for i in range(0,count):
                discardSpecific(target)
                player = choosePlayer(localGame.playerCount, localGame.activePlayer)
                sacrifice(player)
        case cardEffect.MassSacrifice:
            discardHand(target)
            drawCard(target,5)
        case cardEffect.EggOfFortune:
            discardSpecific(target)
            pullCard(choosePlayer(localGame.playerCount, localGame.activePlayer))
        case cardEffect.CaptivatingSpell:
            globalModifier += 3
        case cardEffect.relicAmp:
            for i in range(0,len(heroItems[player])):
                globalModifier += 2(heroItems[player][i]!="None")
        case cardEffect.synergyBoost:
            chosenClass = int(input())
            for i in range(0,len(playerHeroes[player])):
                globalModifier += 2*(Cards[playerHeroes[player][i]]["Class"] == chosenClass)
    if playerLeaders[target] == "Cloaked Sage":
        drawCard(player = target)
    if "Voltclaw Lion" in playerMonsters[target]:
        drawCard(player = target)
    return

def playItem(index, item, target: int) -> None:
    if heroItems[target][index] != "":
        if testingPhase:
            print("An Item is already equipped")
        return
    if not "Warworn Owlbear" in playerMonsters[target]:
        if challenge(): 
            discardPile.append(playerHand[localGame.activePlayer].pop(index))
            return
    heroItems[target][index] = item
    if item == "Morph Mask":
        roll = rollDie()
        match(roll):
            case 1:
                maskClass[target][index] = heroClass.Fighter
            case 2:
                maskClass[target][index] = heroClass.Ranger
            case 3:
                maskClass[target][index] = heroClass.Thief
            case 4:
                maskClass[target][index] = heroClass.Guardian
            case 5:
                maskClass[target][index] = heroClass.Ranger
            case 6:
                maskClass[target][index] = heroClass.Wizard
    elif item == "Chaos Mask":
        roll = randint(1,6) + randint(1,6)
        match(roll):
            case 1 | 2 | 3:
                maskClass[target][index] = heroClass.Warrior
            case 4 | 5 | 6:
                maskClass[target][index] = heroClass.Druid
            case 7 | 8 | 9:
                maskClass[target][index] = heroClass.Berserker
            case 10 | 11 | 12:
                maskClass[target][index] = heroClass.Necromancer
    elif item == "Prism Mask":
        choice = int(input())
        match(choice):
            case 0:
                maskClass[target][index] = heroClass.Fighter
            case 1:
                maskClass[target][index] = heroClass.Ranger
            case 2:
                maskClass[target][index] = heroClass.Thief
            case 3:
                maskClass[target][index] = heroClass.Guardian
            case 4:
                maskClass[target][index] = heroClass.Ranger
            case 5:
                maskClass[target][index] = heroClass.Wizard
            case 6:
                maskClass[target][index] = heroClass.Warrior
            case 7:
                maskClass[target][index] = heroClass.Druid
            case 8:
                maskClass[target][index] = heroClass.Berserker
            case 9:
                maskClass[target][index] = heroClass.Necromancer
            case 10:
                maskClass[target][index] = heroClass.Sorcerer


    if "Wicked Sea Serpent" in playerMonsters[target]:
        drawCard(player=target)
    #Check if you won after equipping a class changing item
    if Cards[item]["Effect"] == cardEffect.Mask: getPartyCounts(target)
    return

def playHero(index,player,loseAP: bool = True) -> None:
    if loseAP:
        reduceAP()
        print(AP)
    if challenge(): return
    global heroItems
    localGame.heroAbilityUsed.append(False)
    print(playerHand[player][index])
    if localGame.gamemode() == 1 or (localGame.gamemode() == 2 and len(playerHeroes[player]) < 5):
        playerHeroes[player].append(playerHand[player].pop(index))
    elif localGame.gamemode() == 2 and len(playerHeroes[player]) == 5:
        tribute = int(input())
        playerHeroes[player][tribute] = playerHand[index]
        playerHand[player].pop(index)
        while len(localGame.heroAbilityUsed) > 5:
            localGame.heroAbilityUsed.pop(5)
    
    if len(heroItems[player]) < len(playerHeroes[player]): #Expands heroItems list to match the playerHeroes length
        heroItems[player].append("")
    if testingPhase: print(f"Items: {heroItems[player]}")
    activateHeroAbility(player,len(playerHeroes[player])-1,True)
    return

def challenge() -> bool:
    global panguardian
    player = 0
    if "Mighty Blade" in playerEffects[localGame.activePlayer-1]:
        return
    hasChallenge = []
    for i in range(1,localGame.count()+1):
        if i != localGame.activePlayer and hasCardEffect(cardEffect.Challenge,i):
                hasChallenge.append(i)
    for i in range(1,len(hasChallenge)+1):
        if askPlayer():
            discardSpecific(i,cardType.Challenge,1,i,False)
            player = i
            continue
    print(f"Player: {player}")
    if player == 0: return False #Breaks if no one challenges
    mainRoll = rollDice(player)
    if playerLeaders[localGame.activePlayer] == "Fist of Reason":
        mainRoll += 2
    challengeRoll = rollDice(player)
    if playerLeaders[player] == "Fist of Reason":
        challengeRoll += 2
    if playerLeaders[player] == "Fierce Panguardian":
        panguardian = True
    if "Bloodwing" in playerMonsters[localGame.activePlayer]:
        discardSpecific(target=player)
    mainRoll += "Titan Wyvern" in playerMonsters[localGame.activePlayer]
    challengeRoll += "Titan Wyvern" in playerMonsters[player]
    mainRoll += modifier()
    challengeRoll += modifier() 
    #TODO make this ^ into one function call
    # Ideally, both rolls are displayed and every player is asked once if they want to use a modifier, then they choose which one to modify
    if "Possessed Plush" in playerMonsters[player]:
        drawCard(player=player)
    if mainRoll < challengeRoll:
        return False
    return True

def modifier() -> int:
    count: int = 0
    netModifier = 0
    if not askAllToModifyOrChallenge:
        listPlayers: list[int] = hasModifier()
        for i in range(1,len(listPlayers)):
            if askPlayer(useModifier):
                netModifier += playModifier(listPlayers[i])
                count += 1
                if i != localGame.activePlayer and "Abyss Queen" in playerMonsters[localGame.activePlayer]:
                    netModifier += 1
    else:
        for i in range(1,localGame.count()+1):
            if askPlayer(output=useModifier):
                netModifier += playModifier(i)
                count += 1
                if i != localGame.activePlayer and "Abyss Queen" in playerMonsters[localGame.activePlayer]:
                    netModifier += 1
    if netModifier != 0:
        for i in range(1,localGame.count()+1):
            if "Crowned Serpent" in playerMonsters[i]:
                drawCard(player = i)
    for i in range(1,localGame.count()+1):
        if "Crowned Serpent" in playerMonsters[i]:
            drawCard(i,count)
    # if "Dragalter" in playerEffects[player-1]:
    #     if bool(input()):
    #         netModifier += dragalterModifier[1]
    #     else:
    #         netModifier -= dragalterModifier[0]
    return netModifier

def playModifier(player) -> int:
    boost = 0
    if not hasModifier(localGame.playerCount):
        if testingPhase: print("You don't have a modifier")
        return 0
    index = int(input("Which Card: "))
    
    if Cards[playerHand[player][index]]["Positive Effect"] == 0:
        boost -= Cards[playerHand[player][index]]["Negative Effect"]
    elif Cards[playerHand[player][index]]["Negative Effect"] == 0:
        boost = Cards[playerHand[player][index]]["Positive Effect"]
    else:
        boostSign = int(input("+ or - (1 or 0): "))
        if boostSign == 1:
            boost = Cards[playerHand[player][index]]["Positive Effect"]
        else:
            boost -= Cards[playerHand[player][index]]["Negative Effect"]
    discardPile.append(playerHand[player].pop(index))
    if playerLeaders[player] == "Protecting Horn":
        bonus = int(input())
        match(bonus):
            case 0:
                boost += 1
            case 1:
                boost -= 1
            case _:
                return boost
    return boost

def pullCard(target: int,reqType: int = cardType.Any, revealHand: bool = False) -> bool:
    #target is who is stolen from, req is true/false for if there is a requirement, reqType is what card type you need to pull or else you dont pull
    index = -1
    if revealHand:
        for i in range(0,len(playerHand[target])):
            print(playerHand[target][i])
        index = int(input())
    else:
        shuffle(playerHand[target])
    pulledCard: str = playerHand[target].pop(index)
    if testingPhase:
        print(f"Pulled Card: {pulledCard}")
    playerHand[localGame.activePlayer].append(pulledCard)
    return (Cards[pulledCard]["Card Type"] == reqType) #return if it matched the type you were looking for

def searchDiscard(player, cardType = cardType.Any, alternateCardType = cardType.Any) -> None: #TODO
    return int(input())

def destroy(index,target,player, shurikitty: bool = False) -> int: #target should be the player you are destroying from
    #Always pops item, but only pops item if it has Decoy Doll
    global heroAbilityUsed
    heroDestroyed = 0
    if "Terratuga" in playerMonsters[target]: return heroDestroyed
    if not "Corrupted Sabretooth" in playerMonsters[player]:
        discardPile.append(heroItems[target].pop(index))
        if heroItems[target][index] != "Decoy Doll": #Protects the hero
            if "Maegisty" in playerEffects[player-1]:
                playerHand[player].append(playerHeroes[target].pop(index))
            else:
                heroDestroyed = playerHeroes[target][index]
                discardPile.append(playerHeroes[target].pop(index))
            heroAbilityUsed.pop(index)
        if playerLeaders[target] == "Brutal Bow":
            drawCard(player)
        for i in range(0,len(playerHeroes[target])):
            if heroItems[target][i] == "Soul Tether":
                if "Maegisty" in playerEffects[player-1]:
                    playerHand[player].append(playerHeroes[target].pop(i))
                else:
                    discardPile.append(playerHeroes[target].pop(i))
                if not shurikitty:
                    discardPile.append(heroItems[target].pop(i))
                else:
                    playerHand[player].append(heroItems[target].pop(i))
        if "Dracos" in playerMonsters[target]:
            drawCard(player = target)
        if "Wandering Behemoth" in playerMonsters[target]:
            drawCard(player = target)
    #else:
    return heroDestroyed

def sacrificeSpecific(target: int,index: int = -1) -> None:
    hasHero = False #in hand
    if "Dragon Wasp" in playerMonsters[target]:
        if askPlayer():
            discardSpecific(count=2,target=target,canCancel=False)
            return
    if "Maegisty" in playerEffects[target-1]:
        playerHand[target].append(playerHeroes[target].pop(index))
        discardPile.append(heroItems[target].pop(index))
    else:
        discardPile.append(playerHeroes[target].pop(index))
        discardPile.append(heroItems[target].pop(index))
    for i in range(0,len(playerHeroes[target])):
        if heroItems[target][i] == "Soul Tether":
            if "Maegisty" in playerEffects[target-1]:
                playerHand[target].append(playerHeroes[target].pop(index))
            else:
                discardPile.append(playerHeroes[target].pop(index))
            discardPile.append(heroItems[target].pop(i))
            discardPile.append(heroItems[target].pop(index))
    if WarriorsAndDruids:
        for i in range(1,localGame.count()+1):
            if "Feral Dragon" in playerMonsters[i]:
                drawCard(player=i)
                continue
    if "Wandering Behemoth" in playerMonsters[target]:
        drawCard(player=target)
    if "Doombringer" in playerMonsters[target]:
        searchDiscard(target)
    if "Saffyre Phoenix" in playerHand[target]:
        for i in range(0,len(playerHand[target])):
            if Cards[playerHand[target][i]]["Card Type"] == cardType.Hero:
                hasHero = True
                continue
        if hasHero:
            if askPlayer():
                index = int(input())
                playHero(index,target)
    return

def sacrifice(target: int,heroClass=heroClass.NoClass, count: int = 1, forcedIndex: int = 0) -> None:
    global heroAbilityUsed
    hasHero = False #in hand
    if "Dragon Wasp" in playerMonsters[target]:
        if askPlayer():
            discardSpecific(count=2,target=target,canCancel=False)
            return
    for i in range(0,count):
        index = chooseHero()
        if "Maegisty" in playerEffects[target-1]:
            playerHand[target].append(playerHeroes[target].pop(index))
            discardPile.append(heroItems[target].pop(index))
        else:
            discardPile.append(playerHeroes[target].pop(index))
            discardPile.append(heroItems[target].pop(index))
        heroAbilityUsed.pop(index)
    for i in range(0,len(playerHeroes[target])):
        if heroItems[target][i] == "Soul Tether":
            if "Maegisty" in playerEffects[target-1]:
                playerHand[target].append(playerHeroes[target].pop(index))
            else:
                discardPile.append(playerHeroes[target].pop(index))
            discardPile.append(heroItems[target].pop(i))
            discardPile.append(heroItems[target].pop(index))
    if WarriorsAndDruids:
        for i in range(1,localGame.count()+1):
            if "Feral Dragon" in playerMonsters[i]:
                drawCard(player=i)
                continue
    if "Wandering Behemoth" in playerMonsters[target]:
        drawCard(player=target)
    if "Doombringer" in playerMonsters[target]:
        for i in range(0,count):
            searchDiscard(target)
    if "Saffyre Phoenix" in playerHand[target]:
        for i in range(0,len(playerHand[target])):
            if Cards[playerHand[target][i]]["Card Type"] == cardType.Hero:
                hasHero = True
                continue
        if hasHero:
            if askPlayer():
                index = int(input())
                playHero(index,target)
    return

def stealHero(playerDestination: int, playerTarget: int) -> None:
    global heroAbilityUsed
    if localGame.count() == 2 and "Calming Voice" in playerEffects[not(localGame.activePlayer-1)+1]:
        print("Cannot steal a hero from this player by Calming Voice's effect")
        return
    if playerTarget == localGame.activePlayer:
        playerTarget = choosePlayer(localGame.playerCount, localGame.activePlayer)
        if "Calming Voice" in playerEffects[playerTarget-1]:
            stealHero(playerDestination,playerTarget)
    index = int(input())
    playerHeroes[playerDestination].append(playerHeroes[playerTarget].pop(index))
    heroItems[playerDestination].append(heroItems[playerTarget].pop(index))
    heroAbilityUsed.pop(index)
    if WarriorsAndDruids:
        for i in range(0,len(playerHeroes[playerTarget])):
            if heroItems[playerTarget][i] == "Cursed Glove":
                playerHeroes[playerDestination].append(playerHeroes[playerTarget].pop(i))
                heroItems[playerDestination].append(heroItems[playerTarget].pop(i))
    return

def tradeHands(targetOne: int, targetTwo: int) -> None:
    playerHand[targetOne], playerHand[targetTwo] = playerHand[targetTwo], playerHand[targetOne]
    return

def allPlayersDiscard(hitSelf: bool = True, type=cardType.Any) -> None:
    for i in range(1,localGame.count()+1):
        if hitSelf or i != localGame.activePlayer:
            discardSpecific(type=type,target=i)
    return

def draw(player) -> None: #Spend AP and draw a card as an action
    if not ("Muscipula Rex" in playerMonsters[localGame.activePlayer] and not localGame.muscipulaRex):
        reduceAP()
    drawCard(player=player)
    if "Lumbering Demon" in playerMonsters[localGame.activePlayer]:
        if askPlayer():
            drawCard(player=player)
            discardSpecific(target=player)
    return

def shuffleGYintoDeck() -> None:
    global mainDeck, discardPile
    mainDeck = discardPile
    discardPile = []
    shuffle(mainDeck)
    return

def drawCard(player: int, count: int = 1) -> None:
    newCount = 0
    shuffle = False
    print(f"Active: {player}")
    if len(mainDeck) < count:
        newCount = count - len(mainDeck)
        count = len(mainDeck)
        shuffle = True
    for i in range(0,count):
        playerHand[player].append(mainDeck.pop())
    discardIndex = []
    if testingPhase:
        print(f"Negative count: {-count}")
    for i in range(-1,-count-1,-1):
        print(f"Index: {i}")
        print(f"Card: {playerHand[player][i]}")
        if Cards[playerHand[player][i]]["Card Type"] == cardType.Modifier and "Rex Major" in playerMonsters[player]:
            if askPlayer("Draw Again?"):
                newCount += 1
        elif Cards[playerHand[player][i]]["Card Type"] == cardType.Challenge and "Calamity Mongrel" in playerMonsters[player]:
            if askPlayer("Discard and Draw 2 More?"):
                newCount += 2
                discardIndex.append(i)
                discardPile.append(playerHand[player].pop(i))
        elif Cards[playerHand[player][i]]["Card Type"] == cardType.Magic and "Orthus" in playerMonsters[player]:
            if askPlayer():
                playMagic(i,player)
        elif Cards[playerHand[player][i]]["Card Type"] == cardType.Item and "Malamammoth" in playerMonsters[player]:
            if askPlayer():
                index = int(input())
                playItem(index,playerHand[player][i],player)
    if testingPhase:
        print(f"newCount: {newCount}")
        print(playerHand[player])
    if shuffle:
        shuffleGYintoDeck()
    if discardIndex:
        for i in range(0,len(discardIndex)):
            discardPile.append(playerHand[player].pop(discardIndex))
    if newCount > 0:
        drawCard(player,newCount)
    return

def attack(dontLoseAP=False) -> None:
    global hunterBanner
    if AP < 2 and not dontLoseAP:
        print("Not enough AP")
        return
    monster = selectMonster()
    if not checkAtkRequirements(monsterField[monster]) and not "Nimble Gray" in playerEffects[localGame.activePlayer-1]:
        print("Doesn't meet Party Requirements")
        return
    if not dontLoseAP:
        reduceAP(2)
    diceRoll = rollDice(localGame.activePlayer-1)
    diceRoll += (playerLeaders[localGame.activePlayer] == "Divine Arrow" or (playerLeaders[localGame.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[localGame.activePlayer]] == "Divine Arrow"))
    if "Reptilian Ripper" in playerMonsters[localGame.activePlayer]:
        diceRoll += 2
    if "Ancient Megashark" in playerMonsters[localGame.activePlayer]:
        diceRoll += 1
    if "Critical Fang" in playerEffects[localGame.activePlayer-1]:
        diceRoll += 4
    for player in range(1,localGame.count()+1): #Checks all player parties
        if player == localGame.activePlayer: #Don't apply the negative to yourself
            continue
        if "Chitin Scourge" in playerMonsters[player]:
            diceRoll -= 1
    if testingPhase:
        diceRoll = 12
    if not hunterBanner and "Hunter Banner" in playerBanners[localGame.activePlayer]:
        if bool(input()):
            diceRoll += 1
            hunterBanner = True
    print(f"Rolled a: {diceRoll}")
    if diceRoll >= Monsters[monsterField[monster]]["Win Roll"]:
        effect = Monsters[monsterField[monster]]["Win Effect"]
    elif diceRoll <= Monsters[monsterField[monster]]["Lose Roll"]:
        effect = Monsters[monsterField[monster]]["Lose Effect"]
    else:
        effect = monsterRollEffect.noEffect
    if testingPhase:
        print(f"Effect: {effect}")
    if playerLeaders[localGame.activePlayer] == "Rhythmic Archer" or (playerLeaders[localGame.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[localGame.activePlayer]] == "Rhythmic Archer"):
        if effect != monsterRollEffect.slay:
            drawCard(localGame.activePlayer)
    
    match(effect):
        case monsterRollEffect.slay:
                if len(playerMonsters[localGame.activePlayer-1]) < 2:
                    if playerLeaders[localGame.activePlayer] == "Raging Manticore" or (playerLeaders[localGame.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[localGame.activePlayer]] == "Raging Manticore"):
                        drawCard(localGame.activePlayer)
                    #Copy the card to the player's field and then replace it with one from the Deck
                    print(f"Monster attacked: {monsterField[monster]}")
                    playerMonsters[localGame.activePlayer].append(monsterField[monster])
                    print(f"Player {localGame.activePlayer}'s Monsters: {playerMonsters[localGame.activePlayer]}")
                    if testingPhase:
                        print(f"{monsterField[monster]} was slain by Player {localGame.activePlayer}")
                    monsterField[monster] = monsterDeck.pop()
                    if testingPhase:
                        print(f"Monsters: {monsterField}")
                    monsterField[monster] = monsterDeck.pop()
                    if playerLeaders[localGame.activePlayer] == "Raging Manticore":
                        drawCard(localGame.activePlayer,2)
                    if testingPhase:
                        print(f"Monsters: {monsterField}")
                else:
                    endGame("Monsters",localGame.activePlayer)
        case monsterRollEffect.discard:
            discardSpecific(localGame.activePlayer)
        case monsterRollEffect.discardTwo:
            discardSpecific(localGame.activePlayer,count=2)
        case monsterRollEffect.discardHand:
            discardHand(localGame.activePlayer)
        case monsterRollEffect.sacrifice:
            sacrifice(player)
        case monsterRollEffect.sacrificeTwo:
            sacrifice(player,count=2)
        case _:
            return
    return

def endGame(typeOfWin: str, winningPlayer: int) -> None:
    localGame.endGame()
    if typeOfWin == "Classes":
        winType = winByClasses
    elif typeOfWin == "Monsters":
        winType = winByMonsters
    elif typeOfWin == "Test":
        winType = winByTest
    print(f"Player {winningPlayer} won by {winType}.")
    return #Goes back to where you were, eventually returning to main, which ends the game loop

def selectMonster() -> int:
    index = int(input("Which Monster: ")) - 1
    if index < 0 or index > 2:
        selectMonster()
    return index

def checkAtkRequirements(monster) -> bool:
    heroCount, classSet = getPartyCounts(localGame.activePlayer)
    if heroCount < Monsters[monster]["Hero Req"]:
        if testingPhase:
            heroReq = Monsters[monster]["Hero Req"]
            print(f"Not enough Heroes: {heroCount} out of {heroReq}")
        return False
    if (Monsters[monster]["Class Req"] != heroClass.NoClass) and not (Monsters[monster]["Class Req"] in classSet):
        if testingPhase:
            classReq = Monsters[monster]["Class Req"]
            print(f"No Hero of class {classReq}")
        return False
    return True

def getPartyCounts(target: int) -> tuple[int,list]: #Returns an int value and a list of enum'd ints
    if testingPhase:
        print("Getting class counts")
    heroCount = len(playerHeroes[target])
    classSet = set() #It's a set for no duplicates
    for card in range(0, heroCount):
        if testingPhase:
            print(f"Item: {heroItems[target][card]}")
        mask = heroItems[target][card]
        if Cards[mask]["Effect"] == cardEffect.Mask:
            if mask == "Morph Mask":
                classSet.add(maskClass[target][card])
            else:
                classSet.add(Cards[heroItems[target][card]]["Mask Type"])
        else:
            classSet.add(Cards[playerHeroes[target][card]]["Class"])
    classSet.add(leaderCurrentType[target])
    if testingPhase:
        print(f"Hero Count: {heroCount}")
        print(f"Classes in Party: {classSet}")
    if len(classSet) >= heroWinCount:
        endGame("Classes", target)
    return heroCount, classSet

def discardHand(player) -> None:
    if not playerHand[localGame.activePlayer]: return #Return if empty
    handSize = len(playerHand[player])
    for card in range(0,handSize):
        discardPile.append(playerHand[player].pop())
    for i in range(1,localGame.count()+1):
        if "Razor Tongue" in playerMonsters[i]:
            drawCard(player=i)
    return

def discardDraw() -> None: #Pay 3 AP, discard your hand, draw 5
    if AP > 2:
        reduceAP(3)
    else:
        print("Not enough AP")
        return
    discardHand(localGame.activePlayer)
    drawCard(localGame.activePlayer,5)
    return

def discardSpecific(target,type=cardType.Any,count=1, canCancel: bool = False) -> int:
    if not playerHand[target]: return
    if len(playerHand[target]) < count: count = len(playerHand[target])
    for i in range(0,count):
        cardIndex = selectFromHand(target,type,canCancel)
        if cardIndex == -1:
            count = i
            continue
        discardPile.append(playerHand[target].pop(cardIndex))
    for i in range(1,localGame.count()+1):
        if "Razor Tongue" in playerMonsters[i] and i != target:
            drawCard(player=i)
    return count

def selectFromHand(target,type=cardType.Any, canCancel: bool = False) -> int:
    cancelled = False #If the player wants to cancel
    index = int(input())-1
    if type != Cards[playerHand[target][index]]["Card Type"]:
        selectFromHand(target,type)
    elif cancelled and canCancel:
        return -1
    return index

def reduceAP(APReduction: int = 1) -> None:
    localGame.AP -= APReduction
    if testingPhase:
        print(f"AP: {AP}")
    return

def updateDecks() -> None:
    #Configs add cards to the deck in use
    heroWinCount = 5
    if WarriorsAndDruids:
        monsterDeck.extend(wadMonsterDeck)
        mainDeck.extend(wadDeck)
        heroWinCount = 7
    if BerserkersAndNecromancers:
        monsterDeck.extend(banMonsterDeck)
        mainDeck.extend(banDeck)
        heroWinCount = 7
    if DragonSorcerers:
        monsterDeck.extend(dsMonsterDeck)
        mainDeck.extend(dsDeck)
    if MonsterExpansion:
        monsterDeck.extend(moeDeck)
    if HereToSleigh:
        mainDeck.extend(htsDeck)
    if BannerQuest:
        monsterDeck.extend(baqMonsterDeck)
        mainDeck.extend(baqDeck)
    if ranked:
        for i in range(0,len(rankedMonsterBanlist)):
            monsterDeck.remove(rankedMonsterBanlist[i])
    return heroWinCount
#Stores the x and y values of a button, as when a button is hidden it loses said values
class position:
    x = 0
    y = 0
    def __init__(self, x, y):
        self.x = x
        self.y = y


localGame = game(2)