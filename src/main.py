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
        self.winCountReq = self.updateDecks() #removes banend cards
        self.gamemode = gamemode #1 is FFA, 2 is 2v2, ranked is a boolean
        self.activePlayer = 1
        self.ranked = ranked
        self.running = running
        self.gameEnded = False
        self.heroAbilityUsed: list[bool] = []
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
            self.chooseLeader(self.playerCount)
        #Everything regarding the monster deck. Banned cards in ranked are already removed
        if testingPhase:
            print("\nMonster Deck:")
        shuffle(monsterDeck)
        self.drawMonsterCard(3)
        for player in range(1,self.playerCount+1,1):
            self.drawCard(player,5)

    def runGame(self): #Keeps the game going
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
                self.endGame()#"Test",1)
            if not playerHand[self.activePlayer]:
                if "Clawed Nightmare" in playerMonsters[self.activePlayer]:
                    first = int(input())
                    second = int(input())
                    self.pullCard(self.activePlayer,first)
                    self.pullCard(self.activePlayer,second)
                if "Goretelodont" in playerMonsters[self.activePlayer]:
                    if askPlayer():
                        self.drawCard(self.activePlayer,3)
                if "Scavenger Griffin" in playerMonsters[self.activePlayer]:
                    self.stealHero(self.activePlayer, self.choosePlayer())
            #All of this code (in the End of Turn section) MUST NOT cause anything to happen visually. It must run quickly before the game ends (if it does)
            #repeats while there is no winner in an outside function

    #All the "Standby Phase" Stuff
    def startTurn(self) -> None:
        self.turnCount += 1
        self.globalModifier = 0
        self.incrementPlayer()
        self.leaderAbilityUsed = False
        self.AP = 3
        if "Mega Slime" in playerMonsters[self.activePlayer]: self.AP += 1
        if testingPhase:
            print("Turn Number:", self.turnCount)
            #if turnCount > 1:
                #print(f"Start of turn effect: {playerLeaders[self.activePlayer]["Start of Turn"]}")
        if (Leaders[playerLeaders[self.activePlayer]]["Start of Turn"] and self.turnCount != 0): #Only for the KickStarter leaders and Individual Exclusive leaders
            self.leaderTypeSwitch(self.activePlayer,self.playerCount)
            if testingPhase:
                print(f"{playerLeaders[self.activePlayer]}: {leaderCurrentType[self.activePlayer]}")
        for hero in range(0,len(playerHeroes[self.activePlayer])): #setup stuff, to make it easier
            if len(self.heroAbilityUsed) <= hero: self.heroAbilityUsed.append(False)
            else: self.heroAbilityUsed[hero] = False

        #Reset the flags
        playerEffects[self.activePlayer] = []
        self.heroAbilityUsed = []
        self.leaderAbilityUsed = False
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

    def endGame(self):
        # if typeOfWin == "Classes":
        #     winType = winByClasses
        # elif typeOfWin == "Monsters":
        #     winType = winByMonsters
        # elif typeOfWin == "Test":
        #     winType = winByTest
        # print(f"Player {winningPlayer} won by {winType}.")
        self.gameEnded = True

    def chooseAction(self) -> None:
        global AP
        print(f"Active Player: {self.activePlayer}")
        while self.AP > 0 and not self.running:
            print(playerHand[self.activePlayer])
            action: str = input("Do:")
            match(action):
                case "end":
                    self.AP = 0
                    return
                case "draw":
                    self.draw(self.activePlayer)
                case "redraw":
                    self.discardDraw()
                case "atk":
                    self.attack()
                case "leader":
                    self.activateLeaderAbility()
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

    def playFromHand(self, card: int, cardClass: int) -> None:
        print(f"Active: {self.activePlayer}")
        match(cardClass):
            case cardType.Hero:
                self.playHero(card,self.activePlayer)
            case cardType.Magic:
                target = int(input(targetStr))
                self.playMagic(card,target)
            case cardType.Item:
                target = int(input(targetStr))
                index = int(input())
                self.playItem(index, playerHand[self.activePlayer][card],target)
        if testingPhase:
            print(playerHand[self.activePlayer])

    def activateLeaderAbility(self) -> None:
        leader=playerLeaders[self.activePlayer]
        #Sets the Unicorn's ability to whatever it copied at the start of the turn
        if leader == "Unstable Unicorn":
            leader = playerLeaders[(unstableUnicornTarget[self.activePlayer])]

        #Checks if it can be activated, pulls index of target leader so UU works
        if self.AP < Leaders[leader]["AP Cost"]:
            print("No AP left")
        elif not Leaders[leader]["Activatable"] or self.leaderAbilityUsed:
            print("Unable to use ability")
        else:
            match leader:
                case "Shadow Claw":
                    target = self.choosePlayer()
                    #Need to get a target in the hand. will do rand for now
                    self.pullCard(self.activePlayer,target)
                    self.AP -= 1
                    self.leaderAbilityUsed = True
                case "Gnawing Dread":
                    self.searchDiscard(self.activePlayer)
                    self.AP -= 2
                    self.leaderAbilityUsed = True
                case "Illusive Trickster":
                    if self.checkHand(cardType.Magic, self.activePlayer):
                        self.discardSpecific(self.activePlayer,cardType.Magic,1)
                        self.drawCard(self.activePlayer,3)
                        self.leaderAbilityUsed = True

    def activateBanner(self):
        banner = playerBanners[self.activePlayer]
        if not self.activatedBanner:
            match(banner):
                case "Bard Banner":
                    self.discardSpecific(self.activePlayer)
                    self.activatedBanner = True
                    self.activateHeroAbility(self.activePlayer,int(input()))
                case "Berserker Banner":
                    self.discardSpecific(self.activePlayer,count=3)
                    self.attack(True)
                case "Druid Banner":
                    self.discardSpecific(self.activePlayer,count=2)
                    self.drawCard(self.activePlayer,2)
                case "Fighter Banner":
                    self.discardSpecific(self.activePlayer,count=2)
                    self.destroy(chooseHero(),chooseHero(),choosePlayer(self.playerCount, self.activePlayer))
                case "Guardian Banner":
                    self.discardSpecific(self.activePlayer)
                    self.searchDiscard(cardType.Modifier)
                case "Necromancer":
                    self.discardSpecific(self.activePlayer,count=2)
                    self.searchDiscard(cardType.Hero)
                    self.playHero(-1,self.activePlayer,False)
                case "Ranger Banner":
                    self.drawCard(self.activePlayer)
                case "Thief Banner":
                    self.discardSpecific(self.activePlayer,count=3)
                    self.stealHero(playerTarget = self.choosePlayer())
                case "Warrior Banner":
                    self.discardSpecific(self.activePlayer)
                    self.playItem(int(input()),playerHand[self.activePlayer][index],self.activePlayer)
                case "Wizard Banner":
                    self.discardSpecific(self.activePlayer)
                    self.playItem(int(input()),playerHand[self.activePlayer][index],self.activePlayer)
            self.activatedBanner = True
    
    def playCards(self,target,count: int = 1,type=cardType.Any) -> None: #When you are forced to (aka given the option)
        index = int(input())
        for i in range(0,count):
            match(type):
                case cardType.Hero:
                    self.playHero(index, target)
                case cardType.Magic:
                    self.playMagic(index, target)
                case cardType.Item:
                    self.playItem(index, playerHand[index], target)
    
    def drawMonsterCard(self,count: int = 1) -> None:
        for i in range(2,2-count,-1):
            monsterField[i] = monsterDeck.pop()

    def trade(self, index: int, target: int, selfTarget: int, active: int) -> None:
        #Swap the heroes
        playerHeroes[target][index],playerHeroes[self.activePlayer][selfTarget] = playerHeroes[self.activePlayer][selfTarget],playerHeroes[target][index]
        #Swap the items
        heroItems[target][index],heroItems[self.activePlayer][selfTarget] = heroItems[self.activePlayer][selfTarget],heroItems[target][index]

    def attack(self,dontLoseAP: bool = False) -> None:
        if self.AP < 2 and not dontLoseAP:
            print("Not enough AP")
            return
        monster = int(input())
        if not self.checkAtkRequirements(monsterField[monster]) and not "Nimble Gray" in playerEffects[self.activePlayer-1]:
            print("Doesn't meet Party Requirements")
            return
        if not dontLoseAP:
            self.AP -= 2
        diceRoll = self.rollDice(self.activePlayer,self.activePlayer-1)
        diceRoll += (playerLeaders[self.activePlayer] == "Divine Arrow" or (playerLeaders[self.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[self.activePlayer]] == "Divine Arrow"))
        if "Reptilian Ripper" in playerMonsters[self.activePlayer]:
            diceRoll += 2
        if "Ancient Megashark" in playerMonsters[self.activePlayer]:
            diceRoll += 1
        if "Critical Fang" in playerEffects[self.activePlayer-1]:
            diceRoll += 4
        for player in range(1,self.playerCount+1): #Checks all player parties
            if player == self.activePlayer: #Don't apply the negative to yourself
                continue
            if "Chitin Scourge" in playerMonsters[player]:
                diceRoll -= 1
        if testingPhase:
            diceRoll = 12
        if not self.hunterBanner and "Hunter Banner" in playerBanners[self.activePlayer]:
            if bool(input()):
                diceRoll += 1
                self.hunterBanner = True
        print(f"Rolled a: {diceRoll}")
        if diceRoll >= Monsters[monsterField[monster]]["Win Roll"]:
            effect = Monsters[monsterField[monster]]["Win Effect"]
        elif diceRoll <= Monsters[monsterField[monster]]["Lose Roll"]:
            effect = Monsters[monsterField[monster]]["Lose Effect"]
        else:
            effect = monsterRollEffect.noEffect
        if testingPhase:
            print(f"Effect: {effect}")
        if playerLeaders[self.activePlayer] == "Rhythmic Archer" or (playerLeaders[self.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[self.activePlayer]] == "Rhythmic Archer"):
            if effect != monsterRollEffect.slay:
                self.drawCard(self.activePlayer)
        
        match(effect):
            case monsterRollEffect.slay:
                    if len(playerMonsters[self.activePlayer-1]) < 2:
                        if playerLeaders[self.activePlayer] == "Raging Manticore" or (playerLeaders[self.activePlayer] == "Unstable Unicorn" and playerLeaders[unstableUnicornTarget[self.activePlayer]] == "Raging Manticore"):
                            self.drawCard(self.activePlayer)
                        #Copy the card to the player's field and then replace it with one from the Deck
                        print(f"Monster attacked: {monsterField[monster]}")
                        playerMonsters[self.activePlayer].append(monsterField[monster])
                        print(f"Player {self.activePlayer}'s Monsters: {playerMonsters[self.activePlayer]}")
                        if testingPhase:
                            print(f"{monsterField[monster]} was slain by Player {self.activePlayer}")
                        monsterField[monster] = monsterDeck.pop()
                        if testingPhase:
                            print(f"Monsters: {monsterField}")
                        monsterField[monster] = monsterDeck.pop()
                        if playerLeaders[self.activePlayer] == "Raging Manticore":
                            self.drawCard(self.activePlayer,2)
                        if testingPhase:
                            print(f"Monsters: {monsterField}")
                    else:
                        self.endGame()#"Monsters",self.activePlayer)
            case monsterRollEffect.discard:
                self.discardSpecific(self.activePlayer)
            case monsterRollEffect.discardTwo:
                self.discardSpecific(self.activePlayer,count=2)
            case monsterRollEffect.discardHand:
                self.discardHand(self.activePlayer)
            case monsterRollEffect.sacrifice:
                self.sacrifice(player)
            case monsterRollEffect.sacrificeTwo:
                self.sacrifice(player,count=2)

    def useHeroAbility(self,hero,player) -> None:
        global playerEffects, globalModifier, AP, canModify, dragalterModifier
        match Cards[hero]["Effect"]:
            case cardEffect.BadAxe:
                index = chooseHero()
                self.destroy(index, self.choosePlayer(), player)
            case cardEffect.PullCard:
                target = self.choosePlayer()
                if self.pullCard(self.activePlayer,target):
                    self.pullCard(self.activePlayer,target)
            case cardEffect.BearyWise:
                self.allPlayersDiscard(hitSelf = False)
                for i in range(self.playerCount-1,-1,-1):
                    print(discardPile[i])
                index = int(input())
                playerHand[player].append(discardPile.pop(-index))
            case cardEffect.ForceDiscard:
                self.discardSpecific(count=2,target=self.choosePlayer(),canCancel=False)
            case cardEffect.PanChucks:
                self.drawCard(player,2)
                #Two separate variables is more efficient than a list
                firstDraw = playerHand[player][-2] 
                secondDraw = playerHand[player][-1]
                if testingPhase:
                    print(f"Drew {firstDraw} and {secondDraw}")
                if Cards[firstDraw]["Effect"] == cardEffect.Challenge:
                    revealCard(-2,player)
                    self.destroy(chooseHero(),self.choosePlayer(),player)
                elif Cards[secondDraw]["Effect"] == cardEffect.Challenge:
                    revealCard(-1,player)
                    self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.QiBear:
                count = int(input())
                for i in range(0,count):
                    count = self.discardSpecific(self.activePlayer,canCancel=True)
                for i in range(0,count):
                    self.destroy(chooseHero(),self.choosePlayer(),player)
                #discard up to 3, pop hero for each
            case cardEffect.ToughTeddy:
                #Every player owning a fighter discards
                hasFighter = False
                for player in range(1,self.playerCount+1):
                    if player == self.activePlayer:
                        continue
                    for j in range(0,len(playerHeroes[player])):
                        if Cards[playerHeroes[player][j]]["Class"] == heroClass.Fighter:
                            hasFighter = True
                            continue
                    if hasFighter:
                        self.discardSpecific(target=player)
            case cardEffect.DodgyDealer:
                target = int(input(targetStr))
                self.tradeHands(self.activePlayer,targetTwo=target)
            case cardEffect.FuzzyCheeks:
                self.drawCard(self.activePlayer)
                self.playCards(player,type = cardType.Hero)
            case cardEffect.GreedyCheeks:
                return
            case cardEffect.LuckyBucky:
                if self.pullCard(self.activePlayer,self.choosePlayer(),cardType.Hero):
                    if askPlayer():
                        self.playHero(-1,player,False)
            case cardEffect.MellowDee:
                self.drawCard(self.activePlayer)
                if Cards[playerHand[self.activePlayer][-1]]["Card Type"] == cardType.Hero:
                    if askPlayer():
                        self.playHero(-1,player,False)
            case cardEffect.TipsyTootie:
                index = int(input())
                selfIndex = int(input())
                self.trade(index, self.choosePlayer(), selfIndex, self.activePlayer)
            case cardEffect.CalmingVoice:
                playerEffects[self.activePlayer-1].append("Calming Voice")
            case cardEffect.HolyCurselifter:
                index = int(input())
                playerHand[player].append(heroItems[player][index])
                heroItems[player][index] = ""
            case cardEffect.IronResolve:
                playerEffects[self.activePlayer-1].append("Iron Resolve")
            case cardEffect.MightyBlade:
                playerEffects[self.activePlayer-1].append("Mighty Blade")
            case cardEffect.VibrantGlow:
                self.globalModifier += 5
            case cardEffect.WiseShield:
                self.globalModifier += 3
            case cardEffect.Bullseye:
                self.excavate(player,3)
            case cardEffect.Hook:
                self.playCards(player,1,cardType.Item)
                self.drawCard(player=player)
                return
            case cardEffect.QuickDraw:
                self.drawCard(player,2)
                indices = []
                if Cards[playerHand[player][-1]]["Card Type"] == cardType.Item:
                    indices.append(-1)
                if Cards[playerHand[player][-2]]["Card Type"] == cardType.Item:
                    indices.append(-2)
                finalIndex = int(input())
                self.playItem(finalIndex, playerHand[player][finalIndex],player)
            case cardEffect.SeriousGrey:
                self.destroy(chooseHero(),self.choosePlayer(),player)
                self.drawCard(player=player)
            case cardEffect.SharpFox:
                target = self.choosePlayer()
                for i in range(0,len(playerHand[target])):
                    print(playerHand[target][i]) #Reveal
            case cardEffect.Wildshot:
                self.drawCard(player,3)
                self.discardSpecific(count=1,target=self.choosePlayer())
            case cardEffect.WilyRed:
                count = 7 - len(playerHand[player])
                self.drawCard(player,count)
            case cardEffect.Meowzio:
                target = self.choosePlayer()
                self.pullCard(self.activePlayer,target)
                self.stealHero(player,target)
            case cardEffect.PlunderingPuma:
                target = self.choosePlayer()
                self.pullCard(self.activePlayer,target)
                self.pullCard(self.activePlayer,target)
                self.drawCard(player=target)
            case cardEffect.Shurikitty:
                self.destroy(chooseHero(),self.choosePlayer(),player, True)
            case cardEffect.SilentShadow:
                target = self.choosePlayer()
                for i in range(0,len(playerHand[target])):
                    print(playerHand[target][i]) #Reveal
                index = int(input())
                playerHand[player].append(playerHand[target].pop(index))
            case cardEffect.SlipperyPaws:
                target = self.choosePlayer()
                self.pullCard(self.activePlayer,target)
                self.pullCard(self.activePlayer,target)
                self.discardSpecific(target=player)
            case cardEffect.SmoothMimimeow:
                for i in range(1,self.playerCount+1):
                    if i == player:
                        continue
                    if playerHand[i]: #Has 1+ cards in hand
                        for j in range(0,len(playerHeroes[i])):
                            if Cards[playerHeroes[i][j]]["Class"] == heroClass.Thief:
                                hasThief = True
                                continue
                        if hasThief:
                            self.pullCard(self.activePlayer,i)
            case cardEffect.BunBun:
                self.searchDiscard(player,cardType.Magic)
            case cardEffect.Fluffy:
                self.destroy(chooseHero(),chooseHero(),self.choosePlayer())
            case cardEffect.Hopper:
                self.sacrifice(self.choosePlayer())
            case cardEffect.Snowball:
                self.drawCard(player)
                if playerHand[player][-1] == cardType.Magic:
                    if askPlayer():
                        self.playMagic(-1,player)
                        self.drawCard(player)
            case cardEffect.Spooky:
                for i in range(1,self.playerCount+1):
                    if i == player:
                        continue
                    if playerHeroes[i]:
                        self.sacrifice(i)             
            case cardEffect.Whiskers:
                self.stealHero(player,self.choosePlayer())
                self.destroy(chooseHero(),chooseHero(),self.choosePlayer())
            case cardEffect.Wiggles:
                hasHero = False
                for i in range(1,self.playerCount+1):
                    if len(playerHeroes[i]) > 0:
                        hasHero = True
                        continue
                if not hasHero: return
                self.stealHero(player,self.choosePlayer())
                self.activateHeroAbility(player,len(playerHeroes[i])-1)
            case cardEffect.BigBuckley:
                self.attack(True)
            case cardEffect.BuckOmens:
                target = int(input())
                for i in range(0,len(playerHand[target])):
                    print(playerHand[target][i])
                index = int(input())
                playerHand[player].append(playerHand[target].pop(index))
                self.playHero(-1,player,False)
            case cardEffect.DoeFallow:
                self.sacrifice(player)
                count = 7-len(playerHand[player])
                self.drawCard(player,count)
            case cardEffect.Maegisty:
                playerEffects[player].append("Maegisty")
            case cardEffect.MagusMoose:
                self.searchDiscard(player, cardType.Hero)
                if askPlayer():
                    self.playHero(-1,player,False)
            case cardEffect.Majestelk:
                self.sacrifice(player)
                playerEffects[player].append("Majestelk")
            case cardEffect.Stagguard:
                playerEffects[player].append("Stagguard")
            case cardEffect.BlindingBlade:
                target = int(input())
                for i in range(0,len(heroItems[target])):
                    playerHand[target].append(heroItems[target].pop(i))
            case cardEffect.CriticalFang:
                playerEffects[player].append("Critical Fang")
            case cardEffect.HardenedHunter:
                count = 0
                for i in range(1,self.playerCount+1):
                    if i == player:
                        continue
                    count += len(playerMonsters[i])
                self.drawCard(player,count)
            case cardEffect.LootingLupo:
                self.drawCard(player,len(heroItems[player]))
            case cardEffect.SilentShield:
                playerEffects[player].append("Silent Shield")
            case cardEffect.TenaciousTimber:
                for i in range(0,len(playerMonsters[player])):
                    self.stealHero(player,self.choosePlayer())
            case cardEffect.WolfgangPack:
                self.globalModifier += len(playerHeroes[player]) - 1
            case cardEffect.Annihilator:
                self.searchDiscard(player, cardType.Challenge)
            case cardEffect.BrawlingSpirit:
                for i in range(1,self.playerCount+1):
                    if len(playerHeroes[i]) > 2:
                        self.sacrifice(i)
            case cardEffect.GruesomeGladiator:
                for i in range(1,self.playerCount+1):
                    if i == player:
                        continue
                    self.pullCard(self.activePlayer,i,revealHand=True)
            case cardEffect.Meowntain:
                self.sacrifice(player)
                self.globalModifier += 5
            case cardEffect.RabidBeast:
                count = int(input())
                if count > len(playerHeroes[player]): count = len(playerHeroes[player])
                for i in range(0,count):
                    self.sacrifice(player)
                    self.destroy(chooseHero(),chooseHero(),self.choosePlayer())
            case cardEffect.RoaryalGuard:
                chosenClass = int(input())
                for i in range(1,self.playerCount+1):
                    for j in range(0,len(playerHeroes[i])):
                        if Cards[playerHeroes[i][j]]["Class"] == chosenClass:
                            playerHand[i].append(playerHeroes[i].pop(j))
                            discardPile.append(heroItems[i].pop(j))
            case cardEffect.ViciousWildcat:
                index = int(input())
                playerMonsters[player].append(monsterField.pop(index))
                self.AP = 0
            case cardEffect.UnbridledFury:
                heroDestroyed = self.destroy(chooseHero(),self.choosePlayer(),player)
                if Cards[heroDestroyed]["Class"] == heroClass.Berserker:
                    self.AP += 1
            case cardEffect.BarkHexer:
                self.allPlayersDiscard(True)
                self.allPlayersDiscard(False)
            case cardEffect.BeholdenRetriever:
                self.sacrifice(player)
                self.searchDiscard(player,cardType.Item,cardType.Hero)
            case cardEffect.BoneCollector:
                index = int(input())
                discardPile.append(heroItems[player].pop(index))
                self.searchDiscard(player, cardType.Hero)
                self.playHero(-1,player,False)
            case cardEffect.BostonTerror:
                target = self.choosePlayer()
                if bool(input()):
                    self.pullCard(self.activePlayer,target)
                else:
                    self.searchDiscard(player)
                    self.searchDiscard(player)
            case cardEffect.GrimPupper:
                for i in range(1,self.playerCount+1):
                    self.sacrifice(i)
            case cardEffect.HollowHusk:
                self.pullCard(self.activePlayer,self.choosePlayer(),cardType.Magic,True)
                if bool(input()):
                    self.playMagic(-1,player)
            case cardEffect.PerfectVessel:
                index = playerHeroes[player].index("Perfect Vessel")
                discardPile.append(playerHeroes[player][index])
                self.stealHero(player,self.choosePlayer())
            case cardEffect.ShadowSaint:
                self.discardSpecific(player,cardType.Modifier)
                canModify = False
            case cardEffect.Dragalter:
                self.discardSpecific(player,cardType.Modifier)
                playerEffects[player].append("Dragalter")
                dragalterModifier = [Cards[discardPile[-1]]["Negative Effect"],Cards[discardPile[-1]]["Positive Effect"]]
            case cardEffect.Dystortivern:
                target = int(input())
                playerLeaders[player],playerLeaders[target] = playerLeaders[target],playerLeaders[player]
            case cardEffect.Extraga:
                for i in range(1,self.playerCount+1):
                    for j in range(0,len(playerHeroes[i])):
                        if Cards[playerHeroes[i][j]]["Class"] == heroClass.Sorcerer:
                            playerHand[i].append(playerHeroes[i].pop(j))
                            discardPile.append(heroItems[i].pop(j))
            case cardEffect.Luut:
                target = self.choosePlayer()
                index = chooseHero()
                destination = chooseHero()
                heroItems[player][destination],heroItems[target][index] = heroItems[target][index],""
            case cardEffect.Mirroryu:
                index = int(input())
                self.useHeroAbility(playerHeroes[player][index],player)
            case cardEffect.Oracon:
                target = self.choosePlayer()
                if self.pullCard(self.activePlayer,target,cardType.Modifier):
                    self.sacrifice(target)
            case cardEffect.Renovern:
                self.searchDiscard(player, cardType.Item)
                self.playItem(-1,playerHand[player][-1],player)
            case cardEffect.Shamanaga:
                self.searchDiscard(player, cardType.Hero)
                self.playHero(-1,player,False)
                self.sacrificeSpecific(player)
            case cardEffect.Smok:
                self.drawCard(player,2)
                if Cards[playerHand[player][-1]]["Card Type"] == cardType.Magic or Cards[playerHand[player][-2]]["Card Type"] == cardType.Magic:
                    self.AP += 1
            case cardEffect.Bearserker:
                target = self.choosePlayer()
                self.discardHand(target)
                self.drawCard(target,3)
            case cardEffect.ComplexIllusion:
                self.drawCard(player,2)
                if Cards[playerHand[player][-1]]["Card Type"] == cardType.Modifier or Cards[playerHand[player][-2]]["Card Type"] == cardType.Modifier:
                    self.AP += 1 #Reveal Card
            case cardEffect.Enchantler:
                count = int(input())
                if count > len(playerHand[player]): count = len(playerHand[player])
                self.discardSpecific(count=count,target=player)
                self.globalModifier += 2*count
            case cardEffect.Hamlet:
                for i in range(1,self.playerCount+1):
                    for j in range(0,len(playerHeroes[i])):
                        if playerHeroes[i][j] == "Hamlet" and i == player:
                            continue
                        if Cards[playerHeroes[i][j]]["Class"] == heroClass.Bard:
                            playerHand[i].append(playerHeroes[i][j])
            case cardEffect.Hoodwink:
                target = self.choosePlayer()
                index = chooseHero()
                secondTarget = self.choosePlayer()
                secondIndex = chooseHero()
                heroItems[target][index],heroItems[secondTarget][secondIndex] = heroItems[secondTarget][secondIndex],heroItems[target][index]
            case cardEffect.PurringBandit:
                for i in range(1,self.playerCount+1):
                    if i == player:
                        continue
                    if len(playerHand[i]) > len(playerHand[player]):
                        self.pullCard(self.activePlayer,i)
            case cardEffect.NimbleGray:
                playerEffects[player].append("Nimble Gray")
            case cardEffect.Mimi:
                self.useHeroAbility(playerHeroes[self.choosePlayer()][chooseHero()], player)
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
                self.drawCard(player,2)
            case cardEffect.SearchDiscard:
                self.searchDiscard(player, Cards[hero]["Search Target"])
            case cardEffect.StealHero:
                self.stealHero(player,self.choosePlayer())
            case cardEffect.PullAndPlay:
                self.pullCard(self.activePlayer, self.choosePlayer(), Cards[hero]["Search Target"], True)
            case cardEffect.Play2:
                self.playCards(self.activePlayer,2,type=Cards[hero]["Search Target"])

    def activateHeroAbility(self, player: int, index: int, summoned: bool = False) -> None:
        global AP, silverLining, panguardian, heroAbilityUsed
        if self.heroAbilityUsed[index] and not heroItems[player][index] == "Bottomless Bag" and not self.bardBanner:
            if testingPhase:
                print("Ability already activated this turn")
            return
        if heroItems[player][index] == "Sealing Key":
            return
        if (self.AP < 1 or (self.AP < 2 and heroItems[player][index] == "Soulbound Grimoire")) and not summoned:
            print("No AP")
            return
        if not summoned:
            if heroItems[player][index] == "Soulbound Grimoire":
                self.AP -= 1
            self.AP -= 1
        diceRoll = self.rollDice(player,index) #includes item buffs
        index = len(playerHeroes[self.activePlayer])-1
        #card = playerHeroes[self.activePlayer][index]
        #print(f"Required: {Cards[card]["Effect Roll"]}")
        if not panguardian:
            diceRoll += self.modifier()
        if heroItems[player][index] == "Goblet of Caffeination" and diceRoll < Cards[playerHeroes[player][index]]["Effect Roll"]: 
            if askPlayer():
                discardPile.append(heroItems[player][index])
                heroItems[player][index] = ""
                diceRoll = self.rollDice(player,index)
                if not panguardian:
                    diceRoll += self.modifier()
        print(playerHeroes[player][index])
        if diceRoll >= Cards[playerHeroes[player][index]]["Effect Roll"]:
            if not self.bardBanner:
                self.heroAbilityUsed[index] = True
            #Leaders
            if playerLeaders[player] == "Veiled Raider" and diceRoll >= 12:
                self.stealHero(player,self.choosePlayer())
            #Monsters
            if "Arctic Aries" in playerMonsters[player]:
                self.drawCard(player=player)
            #Items
            if heroItems[player][index] == "Suspiciously Shiny Coin":
                self.discardSpecific(player)
            self.useHeroAbility(playerHeroes[player][index],player)
        elif heroItems[player][index] != "": #If it has an item, run the item checks
            #Items
            if heroItems[player][index] == "Particularly Rusty Coin":
                self.drawCard(player,1)
            elif heroItems[player][index] == "Temporal Hourglass":
                self.AP += 1
            elif heroItems[player][index] == "Silver Lining":
                silverLining = True
            elif heroItems[player][index] == "Dragon's Bile":
                self.sacrifice(target=player)
        #Leaders
        if playerLeaders[player] == "Mystical Maestro" and diceRoll <= 4:
            self.drawCard(player=player)
        if "Reef Ripper" in playerMonsters[player] and diceRoll < Cards[playerHeroes[player][index]]["Effect Roll"]:
            self.drawCard(player=player)
        #TODO Here to Sleigh: Freshly Sharpened Skates / Milk and Cookies

    def playMagic(self, index, target: int) -> None: #Play a magic card from your hand. Target is who it's used on
        global AP 
        discardPile.append(playerHand[target].pop(index))
        match(Cards[playerHand[target][index]]["Effect"]):
            case cardEffect.CallToTheFallen:
                self.searchDiscard(target,cardType.Hero)
            case cardEffect.CriticalBoost:
                self.drawCard(target,3)
                self.discardSpecific(target)
            case cardEffect.DestructiveSpell:
                self.discardSpecific(target)
                self.destroy(chooseHero(),chooseHero(),self.choosePlayer())
            case cardEffect.EnchantedSpell:
                global globalModifier
                self.globalModifier += 2
            case cardEffect.EntanglingTrap:
                self.discardSpecific(target,count=2)
                self.stealHero(target,self.choosePlayer())
            case cardEffect.ForcedExchange:
                selfIndex = int(input())
                target = int(input(targetStr))
                self.trade(index,self.choosePlayer(),selfIndex, self.activePlayer)
                return
            case cardEffect.WindsOfChange:
                for i in range(1,self.playerCount+1):
                    for i in range(0,len(heroItems[i])):
                        playerHand[i].append(heroItems[i].pop())
            case cardEffect.BeastCall:
                monsterDeck.insert(0,monsterField[0])
                monsterDeck.insert(0,monsterField[1])
                monsterDeck.insert(0,monsterField[2])
                monsterField[0] = monsterDeck.pop()
                monsterField[1] = monsterDeck.pop()
                monsterField[2] = monsterDeck.pop()
                self.AP += 1
            case cardEffect.RapidRefresh:
                self.discardHand(target)
                self.drawCard(target,4)
            case cardEffect.LightningLabrys:
                count = int(input())
                if count > len(playerHand[self.activePlayer]):
                    count = len(playerHand[self.activePlayer])
                for i in range(0,count):
                    self.discardSpecific(target)
                    player = self.choosePlayer()
                    self.sacrifice(player)
            case cardEffect.MassSacrifice:
                self.discardHand(target)
                self.drawCard(target,5)
            case cardEffect.EggOfFortune:
                self.discardSpecific(target)
                self.pullCard(self.activePlayer,self.choosePlayer())
            case cardEffect.CaptivatingSpell:
                self.globalModifier += 3
            case cardEffect.relicAmp:
                for i in range(0,len(heroItems[target])):
                    globalModifier += 2 * (heroItems[target][i]!="None")
            case cardEffect.synergyBoost:
                chosenClass = int(input())
                for i in range(0,len(playerHeroes[target])):
                    globalModifier += 2*(Cards[playerHeroes[target][i]]["Class"] == chosenClass)
        if playerLeaders[target] == "Cloaked Sage":
            self.drawCard(player = target)
        if "Voltclaw Lion" in playerMonsters[target]:
            self.drawCard(player = target)
        return

    def playItem(self, index, item, target: int) -> None:
        if heroItems[target][index] != "":
            if testingPhase:
                print("An Item is already equipped")
            return
        if not "Warworn Owlbear" in playerMonsters[target]:
            if self.challenge(): 
                discardPile.append(playerHand[self.activePlayer].pop(index))
                return
        heroItems[target][index] = item
        if item == "Morph Mask":
            roll = randint(1,6) #rollDie()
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
            self.drawCard(player=target)
        #Check if you won after equipping a class changing item
        if Cards[item]["Effect"] == cardEffect.Mask: self.getPartyCounts(target)

    def playHero(self,index,player,loseAP: bool = True) -> None:
        if loseAP:
            self.AP -= 1
            print(self.AP)
        if self.challenge(): return
        global heroItems
        self.heroAbilityUsed.append(False)
        print(playerHand[player][index])
        if self.gamemode == 1 or (self.gamemode == 2 and len(playerHeroes[player]) < 5):
            playerHeroes[player].append(playerHand[player].pop(index))
        elif self.gamemode == 2 and len(playerHeroes[player]) == 5:
            tribute = int(input())
            playerHeroes[player][tribute] = playerHand[index]
            playerHand[player].pop(index)
            while len(self.heroAbilityUsed) > 5:
                self.heroAbilityUsed.pop(5)
        
        if len(heroItems[player]) < len(playerHeroes[player]): #Expands heroItems list to match the playerHeroes length
            heroItems[player].append("")
        if testingPhase: print(f"Items: {heroItems[player]}")
        self.activateHeroAbility(player,len(playerHeroes[player])-1,True)

    def challenge(self) -> bool:
        global panguardian
        player = 0
        if "Mighty Blade" in playerEffects[self.activePlayer-1]: return False
        hasChallenge = []
        for i in range(1,self.playerCount+1):
            if i != self.activePlayer and self.hasCardEffect(cardEffect.Challenge,i):
                    hasChallenge.append(i)
        for i in range(1,len(hasChallenge)+1):
            if askPlayer():
                self.discardSpecific(i,cardType.Challenge)
                player = i
                continue
        print(f"Player: {player}")
        if player == 0: return False #Breaks if no one challenges
        mainRoll = self.rollDice(self.activePlayer)
        if playerLeaders[self.activePlayer] == "Fist of Reason":
            mainRoll += 2
        challengeRoll = self.rollDice(player)
        if playerLeaders[player] == "Fist of Reason":
            challengeRoll += 2
        if playerLeaders[player] == "Fierce Panguardian":
            panguardian = True
        if "Bloodwing" in playerMonsters[self.activePlayer]:
            self.discardSpecific(target=player)
        mainRoll += "Titan Wyvern" in playerMonsters[self.activePlayer]
        challengeRoll += "Titan Wyvern" in playerMonsters[player]
        mainRoll += self.modifier()
        challengeRoll += self.modifier() 
        #TODO make this ^ into one function call
        # Ideally, both rolls are displayed and every player is asked once if they want to use a modifier, then they choose which one to modify
        if "Possessed Plush" in playerMonsters[player]:
            self.drawCard(player=player)
        if mainRoll < challengeRoll:
            return False
        return True

    def modifier(self) -> int:
        count: int = 0
        netModifier = 0
        if not askAllToModifyOrChallenge:
            listPlayers: list[int] = self.hasModifier()
            for i in range(1,len(listPlayers)):
                if askPlayer(useModifier):
                    netModifier += self.playModifier(listPlayers[i], self.playerCount)
                    count += 1
                    if i != self.activePlayer and "Abyss Queen" in playerMonsters[self.activePlayer]:
                        netModifier += 1
        else:
            for i in range(1,self.playerCount+1):
                if askPlayer(output=useModifier):
                    netModifier += self.playModifier(i, self.playerCount)
                    count += 1
                    if i != self.activePlayer and "Abyss Queen" in playerMonsters[self.activePlayer]:
                        netModifier += 1
        if netModifier != 0:
            for i in range(1,self.playerCount+1):
                if "Crowned Serpent" in playerMonsters[i]:
                    self.drawCard(player = i)
        for i in range(1,self.playerCount+1):
            if "Crowned Serpent" in playerMonsters[i]:
                self.drawCard(i,count)
        #TODO add Dragalter's effects
        # if "Dragalter" in playerEffects[player]:
        #     if bool(input()):
        #         netModifier += dragalterModifier[1]
        #     else:
        #         netModifier -= dragalterModifier[0]
        return netModifier

    def sacrificeSpecific(self,target: int,index: int = -1):
        hasHero = False #in hand
        if "Dragon Wasp" in playerMonsters[target]:
            if askPlayer():
                self.discardSpecific(count=2,target=target,canCancel=False)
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
            for i in range(1,self.playerCount+1):
                if "Feral Dragon" in playerMonsters[i]:
                    self.drawCard(player=i)
                    continue
        if "Wandering Behemoth" in playerMonsters[target]:
            self.drawCard(player=target)
        if "Doombringer" in playerMonsters[target]:
            self.searchDiscard(target)
        if "Saffyre Phoenix" in playerHand[target]:
            for i in range(0,len(playerHand[target])):
                if Cards[playerHand[target][i]]["Card Type"] == cardType.Hero:
                    hasHero = True
                    continue
            if hasHero:
                if askPlayer():
                    index = int(input())
                    self.playHero(index,target)

    def destroy(self, index, target, player, shurikitty: bool = False) -> str: 
        #index: index of hero in party, target: player you are destroying monster from, player: the player activating the destruction effect
        #Always pops item, but only pops item if it has Decoy Doll
        heroDestroyed = ""
        if "Terratuga" in playerMonsters[target]: return heroDestroyed
        if not "Corrupted Sabretooth" in playerMonsters[player]:
            discardPile.append(heroItems[target].pop(index))
            if heroItems[target][index] != "Decoy Doll": #Protects the hero
                if "Maegisty" in playerEffects[target]:
                    playerHand[target].append(playerHeroes[target].pop(index))
                else:
                    heroDestroyed = playerHeroes[target][index]
                    discardPile.append(playerHeroes[target].pop(index))
                self.heroAbilityUsed.pop(index)
            if playerLeaders[player] == "Brutal Bow":
                self.drawCard(player)
            for i in range(0,len(playerHeroes[target])):
                if heroItems[target][i] == "Soul Tether":
                    if "Maegisty" in playerEffects[player]:
                        playerHand[target].append(playerHeroes[target].pop(i))
                    else:
                        discardPile.append(playerHeroes[target].pop(i))
                    if not shurikitty:
                        discardPile.append(heroItems[target].pop(i))
                    else:
                        playerHand[target].append(heroItems[target].pop(i))
            if "Dracos" in playerMonsters[target]:
                self.drawCard(target)
            if "Wandering Behemoth" in playerMonsters[target]:
                self.drawCard(target)
        #else:
        return heroDestroyed

    def searchDiscard(self, player, cardType = cardType.Any, alternateCardType = cardType.Any) -> None:
        validTargets: list[int] = []
        if not cardType == cardType.Any:
            for i in range(len(discardPile),0,-1):
                if Cards[discardPile[i]]["Card Type"] == cardType:
                    print(f"{i}, {discardPile[i]}")
                    validTargets.append(i)
        playerHand[player].append(discardPile.pop(validTargets[int(input())]))
    
    def sacrifice(self, target: int,heroClass=heroClass.NoClass, count: int = 1, forcedIndex: int = 0) -> None:
        global heroAbilityUsed
        hasHero = False #in hand
        if "Dragon Wasp" in playerMonsters[target]:
            if askPlayer():
                self.discardSpecific(count=2,target=target,canCancel=False)
                return
        for i in range(0,count):
            index = chooseHero()
            if "Maegisty" in playerEffects[target-1]:
                playerHand[target].append(playerHeroes[target].pop(index))
                discardPile.append(heroItems[target].pop(index))
            else:
                discardPile.append(playerHeroes[target].pop(index))
                discardPile.append(heroItems[target].pop(index))
            self.heroAbilityUsed.pop(index)
        for i in range(0,len(playerHeroes[target])):
            if heroItems[target][i] == "Soul Tether":
                if "Maegisty" in playerEffects[target-1]:
                    playerHand[target].append(playerHeroes[target].pop(index))
                else:
                    discardPile.append(playerHeroes[target].pop(index))
                discardPile.append(heroItems[target].pop(i))
                discardPile.append(heroItems[target].pop(index))
        if WarriorsAndDruids:
            for i in range(1,self.playerCount+1):
                if "Feral Dragon" in playerMonsters[i]:
                    self.drawCard(player=i)
                    continue
        if "Wandering Behemoth" in playerMonsters[target]:
            self.drawCard(player=target)
        if "Doombringer" in playerMonsters[target]:
            for i in range(0,count):
                self.searchDiscard(target)
        if "Saffyre Phoenix" in playerHand[target]:
            for i in range(0,len(playerHand[target])):
                if Cards[playerHand[target][i]]["Card Type"] == cardType.Hero:
                    hasHero = True
                    continue
            if hasHero:
                if askPlayer():
                    index = int(input())
                    self.playHero(index,target)

    def stealHero(self, playerDestination: int, playerTarget: int) -> None:
        global heroAbilityUsed
        if self.playerCount == 2 and "Calming Voice" in playerEffects[not(self.activePlayer-1)+1]:
            print("Cannot steal a hero from this player by Calming Voice's effect")
            return
        if playerTarget == self.activePlayer:
            playerTarget = self.choosePlayer()
            if "Calming Voice" in playerEffects[playerTarget-1]:
                self.stealHero(playerDestination,playerTarget)
        index = int(input())
        playerHeroes[playerDestination].append(playerHeroes[playerTarget].pop(index))
        heroItems[playerDestination].append(heroItems[playerTarget].pop(index))
        self.heroAbilityUsed.pop(index)
        if WarriorsAndDruids:
            for i in range(0,len(playerHeroes[playerTarget])):
                if heroItems[playerTarget][i] == "Cursed Glove":
                    playerHeroes[playerDestination].append(playerHeroes[playerTarget].pop(i))
                    heroItems[playerDestination].append(heroItems[playerTarget].pop(i))

    def tradeHands(self, targetOne: int, targetTwo: int) -> None:
        playerHand[targetOne], playerHand[targetTwo] = playerHand[targetTwo], playerHand[targetOne]

    def playModifier(self, player, playerCount) -> int:
        boost = 0
        if not self.hasModifier():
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
        return boost

    def pullCard(self, destination: int, target: int, reqType = cardType.Any, revealHand: bool = False) -> bool:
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
        playerHand[destination].append(pulledCard)
        return (Cards[pulledCard]["Card Type"] == reqType) #return if it matched the type you were looking for

    def rollDice(self, player: int, index: int = 0) -> int:
        diceRoll = randint(1,6) + randint(1,6)
        if player == self.activePlayer:
            diceRoll += self.globalModifier
        diceRoll += "Anuran Cauldron" in playerMonsters[player]
        if "Majestelk" in playerEffects[player]:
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
                    index = self.selectFromHand(player,canCancel=True)
                    if index == -1:
                        continue
                    discardPile.append(heroItems[player].pop(index))
                    diceRoll += 2
            elif equippedItem == "Mysterious Feather":
                index = self.selectFromHand(player,canCancel=True)
                if index != -1:
                    discardPile.append(heroItems[player].pop(index))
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
                    self.discardSpecific(self.activePlayer)
                    diceRoll += 1
            
        for i in range(1,self.playerCount+1):
            if playerLeaders[i] == "Noble Shaman" and not nobleShamanUsed:
                if askPlayer():
                    diceRoll -= 1
                    nobleShamanUsed = True
        if testingPhase: print(f"Rolled: {diceRoll}")
        return diceRoll

    def allPlayersDiscard(self, hitSelf: bool = True, type=cardType.Any) -> None:
        for i in range(1,self.playerCount+1):
            if hitSelf or i != self.activePlayer:
                self.discardSpecific(type=type,target=i)

    def draw(self, player: int) -> None: #Spend AP and draw a card as an action
        if not ("Muscipula Rex" in playerMonsters[localGame.activePlayer] and not self.muscipulaRex):
            self.AP -= 1
        self.drawCard(player=player)
        if "Lumbering Demon" in playerMonsters[localGame.activePlayer]:
            if askPlayer():
                self.drawCard(player=player)
                self.discardSpecific(target=player)

    def drawCard(self, player: int, count: int = 1) -> None:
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
                    self.playMagic(i,player)
            elif Cards[playerHand[player][i]]["Card Type"] == cardType.Item and "Malamammoth" in playerMonsters[player]:
                if askPlayer():
                    index = int(input())
                    self.playItem(index,playerHand[player][i],player)
        if testingPhase:
            print(f"newCount: {newCount}")
            print(playerHand[player])
        if shuffle:
            shuffleGYintoDeck()
        if discardIndex:
            for i in range(0,len(discardIndex)):
                discardPile.append(playerHand[player].pop(discardIndex[i]))
        if newCount > 0:
            self.drawCard(player,newCount)

    def checkAtkRequirements(self,monster) -> bool:
        heroCount, classSet = self.getPartyCounts(self.activePlayer)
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

    def getPartyCounts(self, target: int) -> tuple[int,set]: #Returns an int value and a list of enum'd ints
        if testingPhase:
            print("Getting class counts")
        heroCount = len(playerHeroes[target])
        classSet: set = set() #It's a set for no duplicates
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
        if len(classSet) >= self.heroWinCount:
            self.endGame()#"Classes", target)
        return heroCount, classSet

    def discardHand(self, player) -> None:
        if not playerHand[self.activePlayer]: return #Return if empty
        handSize = len(playerHand[player])
        for card in range(0,handSize):
            discardPile.append(playerHand[player].pop())
        for i in range(1,self.playerCount+1):
            if "Razor Tongue" in playerMonsters[i]:
                self.drawCard(player=i)

    def discardDraw(self) -> None: #Pay 3 AP, discard your hand, draw 5
        if self.AP > 2:
            self.AP -= 3
        else:
            print("Not enough AP")
            return
        self.discardHand(localGame.activePlayer)
        self.drawCard(localGame.activePlayer,5)

    def discardSpecific(self, target, type=cardType.Any, count=1, canCancel: bool = False) -> int:
        if not playerHand[target]: return 0
        if len(playerHand[target]) < count: count = len(playerHand[target])
        for i in range(0,count):
            cardIndex = self.selectFromHand(target,type,canCancel)
            if cardIndex == -1:
                count = i
                continue
            discardPile.append(playerHand[target].pop(cardIndex))
        for i in range(1,self.playerCount+1):
            if "Razor Tongue" in playerMonsters[i] and i != target:
                self.drawCard(i)
        return count

    def updateDecks(self):
        #Configs add cards to the deck in use
        self.heroWinCount = 5
        if WarriorsAndDruids:
            monsterDeck.extend(wadMonsterDeck)
            mainDeck.extend(wadDeck)
            self.heroWinCount = 7
        if BerserkersAndNecromancers:
            monsterDeck.extend(banMonsterDeck)
            mainDeck.extend(banDeck)
            self.heroWinCount = 7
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
        if self.ranked:
            for i in range(0,len(rankedMonsterBanlist)):
                monsterDeck.remove(rankedMonsterBanlist[i])

    def selectFromHand(self, target,type=cardType.Any, canCancel: bool = False) -> int:
        cancelled = False #If the player wants to cancel
        index = int(input())-1
        if type != Cards[playerHand[target][index]]["Card Type"]:
            self.selectFromHand(target,type)
        elif cancelled and canCancel:
            return -1
        return index

    def chooseLeader(self, playerCount) -> None: #Pick your leader at the start of the game. Only used in casual
        if testingPhase:
            print("Leader Section:\n")
        for i in range(1, playerCount+1):
            leaderCurrentType[i] = Leaders[(playerLeaders[i])]["Class"]
            if testingPhase:
                print(f"Player {i}: {playerLeaders[i]}, Class: {leaderCurrentType[i]}")

    #For the KSE/IE leaders, asks player if they want to switch types, then switches if they say yes
    def leaderTypeSwitch(self, activePlayer: int, playerCount) -> None:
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
                case "Mystical Maestro":
                    #Wizard/Bard
                    if leaderType == heroClass.Wizard:
                        leaderCurrentType[activePlayer] = heroClass.Bard
                    else:
                        leaderCurrentType[activePlayer] = heroClass.Wizard
                case "Veiled Raider":
                    #Guardian/Thief
                    if leaderType == heroClass.Guardian:
                        leaderCurrentType[activePlayer] = heroClass.Thief
                    else:
                        leaderCurrentType[activePlayer] = heroClass.Guardian
                case "Unstable Unicorn":
                    #Copy another Leader
                    if playerCount == 2:
                        if activePlayer == 1:
                            unstableUnicornTarget[activePlayer] = 2
                        else:
                            unstableUnicornTarget[activePlayer] = 1
                    else:
                        unstableUnicornTarget[activePlayer] = self.choosePlayer()
                case "Fierce Panguardian":
                    #Guardian/Fighter
                    if leaderType == heroClass.Guardian:
                        leaderCurrentType[activePlayer] = heroClass.Fighter
                    else:
                        leaderCurrentType[activePlayer] = heroClass.Guardian
                case "Illusive Trickster":
                    #Wizard/Thief
                    if leaderType == heroClass.Wizard:
                        leaderCurrentType[activePlayer] = heroClass.Thief
                    else:
                        leaderCurrentType[activePlayer] = heroClass.Wizard
                case "Rhythmic Archer":
                    #Bard/Ranger
                    if leaderType == heroClass.Bard:
                        leaderCurrentType[activePlayer] = heroClass.Ranger
                    else:
                        leaderCurrentType[activePlayer] = heroClass.Bard

    def choosePlayer(self, req: str = "") -> int:
        if self.playerCount == 2: 
            player = not(self.activePlayer - 1) + 1
            otherPlayer = player
        else:
            otherPlayer = int(input())
        match(req):
            case "hasCard": #has card in hand
                player = int(input())
                if not playerHand[self.activePlayer] or (not playerHand[otherPlayer] and self.playerCount == 2):
                    self.choosePlayer(req = "hasCard")   
            case "hasHero":
                player = int(input())
                if not playerHeroes[self.activePlayer] or (not playerHeroes[otherPlayer] and self.playerCount == 2):
                    self.choosePlayer(req = "hasHero")
            case "": #Non-specific, no requirements
                if self.playerCount == 2: 
                    return player
                else:
                    player = int(input())
        return player
    
    def checkHand(self, cardType, player: int) -> bool:
        for card in playerHand[player]:
            if Cards[(playerHand[player][card])]["Card Type"] == cardType:
                return True
        return False
    
    def hasModifier(self) -> list[int]:
        hasChallenge: list[int] = []
        stagguardPlayer = -1
        for i in range(0,self.playerCount):
            if "Stagguard" in playerEffects[i]:
                stagguardPlayer: int = i
        for j in range(1,self.playerCount+1):
            if not(stagguardPlayer == -1 or j == stagguardPlayer):
                continue
            for k in range(0,len(playerHand[j])):
                if Cards[playerHand[j][k]]["Card Type"] == cardType.Modifier:
                    hasChallenge.append(j)
        return hasChallenge

    def hasCardEffect(self, effect,player) -> bool:
        for i in range(0,len(playerHand[player])):
            if Cards[playerHand[player][i]]["Effect"] == effect:
                return True
        return False
    
    def excavate(self, player, count, type=cardType.Any) -> None:
        matches: int = 0
        for i in range(-1,-count-1):
            print(mainDeck[i])
            if Cards[mainDeck[i]]["Card Type"] == type:
                matches += 1
        if type == cardType.Any or matches > 1: #Multiple selectable cards
            choice = int(input())
            playerHand[player].append(mainDeck.pop(choice))
        elif matches == 0: return #No cards of the right type
        else: #One card of the right type
            index = 0
            for i in range(-1,-count-1):
                if Cards[mainDeck[i]]["Card Type"] == type:
                    index = i
            playerHand[player].append(mainDeck[index])

#Stores the x and y values of a button, as when a button is hidden it loses said values
class position:
    x = 0
    y = 0
    def __init__(self, x, y):
        self.x = x
        self.y = y

localGame = game(2)