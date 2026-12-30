from config import *
from cards import *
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
    __slots__ = ('playerCount','gamemode','turnCount','activePlayer','heroAbilityUsed','leaderAbilityUsed','gameEnded',
                 'discardPile','p1Discard','p2Discard','playerLeaders','unstableUnicornTarget','playerMonsters','playerHeroes',
                 'heroItems','maskClass','playerBanners','playerEffects','playerHand','monsterField','nobleShamanUsed','leaderCurrentType',
                 'muscipulaRex','canModify','activatedBanner','hunterBanner','dragalterModifier','globalModifier','AP','WarriorsAndDruids',
                 'BerserkersAndNecromancers','DragonSorcerers','BannerQuest','HereToSleigh','KSEAndLimited','MonsterExpansion',
                 'ExtraEnemyMonsterSlot','winCountReq','manualControlMode','testingPhase')#,'ranked')
    def __init__(self, playerCount: int, gamemode: int = 1, 
                 WarriorsAndDruids: bool = False, BerserkersAndNecromancers: bool = False, DragonSorcerers: bool = False, MonsterExpansion: bool = False,
                 BannerQuest: bool = False, HereToSleigh: bool = False, KSEAndLimited: bool = False):#, ranked: bool = False):
        self.playerCount = playerCount
        self.turnCount = 0
        self.gamemode = gamemode #1 is FFA, 2 is 2v2, ranked is separate since there is ranked 1v1 and 2v2
        self.activePlayer = 0
        #self.ranked = ranked
        self.heroAbilityUsed: list[list[bool]] = [[False],[False],[False],[False],[False],[False],[False]]
        self.leaderAbilityUsed = False
        self.gameEnded = False
        #Game State Variables
        self.discardPile = []
        #self.p1Discard = [] #Used for Ranked
        #self.p2Discard = [] #Used for Ranked
        self.playerLeaders = {0 : "None", 1 : "None", 2 : "None", 3 : "None", 4 : "None", 5 : "None"}
        self.unstableUnicornTarget = {0 : 0, 1 : 1, 2 : 2, 3 : 3, 4 : 4, 5 : 5}
        self.playerMonsters = [[],[],[],[],[],[]] #These all have 7 items, since activeplayer starts at 1,
        self.playerHeroes   = [[],[],[],[],[],[]] #and I'm not manually typing -1 into every []
        self.heroItems      = [[],[],[],[],[],[]] #I should just change activePlayer, but I'm not doing that.
        self.maskClass      = [[],[],[],[],[],[]]
        self.playerBanners  = [[],[],[],[],[],[]]
        self.playerEffects  = [[],[],[],[],[],[]]
        self.playerHand     = [[],[],[],[],[],[]]
        self.monsterField   = ["None","None","None"]
        self.leaderCurrentType = {0 : heroClass.NoClass, 1 : heroClass.NoClass, 2 : heroClass.NoClass, 3 : heroClass.NoClass, 4 : heroClass.NoClass, 5 : heroClass.NoClass}
        #Card Effects
        self.nobleShamanUsed = False
        self.muscipulaRex = False
        self.canModify = False
        self.activatedBanner = False
        self.hunterBanner = False
        self.dragalterModifier = [0,0]
        self.globalModifier = 0
        self.AP = 3
        #Function Declarations
        self.WarriorsAndDruids  = WarriorsAndDruids
        self.BerserkersAndNecromancers = BerserkersAndNecromancers
        self.DragonSorcerers = DragonSorcerers
        self.BannerQuest = BannerQuest
        self.HereToSleigh = HereToSleigh
        self.KSEAndLimited = KSEAndLimited
        self.ExtraEnemyMonsterSlot = self.MonsterExpansion = MonsterExpansion
        self.winCountReq: int = self.updateDecks() #Removes banned cards

        #Debug
        self.manualControlMode = False
        self.testingPhase = True

    def useTestDeck(self, testDeck: list[str]):
        global mainDeck
        mainDeck = testDeck
        if verboseMode: print(f"Main Deck: {mainDeck}")

    def incrementPlayer(self):
        if not self.turnCount == 1:
            if self.activePlayer == self.playerCount - 1:
                self.activePlayer = 0
            else:
                self.activePlayer += 1

    def startGame(self):
        if self.testingPhase:
            print("PreGame Phase started\n")

        #if not self.ranked:      
        shuffle(mainDeck)
        if self.testingPhase:
            print(f"Main Deck: {mainDeck}")
        self.chooseLeader(self.playerCount)
        #else:
            # shuffle(p1Deck)
            # shuffle(p2Deck)
            #Determines who goes first. Flips a coin for which player
            #if not flipCoin(): self.incrementPlayer()

        #Everything regarding the monster deck. Banned cards in ranked are already removed
        if self.testingPhase:
            print("\nMonster Deck:")
        shuffle(monsterDeck)
        self.drawMonsterCard(3)
        for player in range(1,self.playerCount+1,1):
            self.drawCard(player,5)

        self.runGame()

    def runGame(self): #Keeps the game going
        while not self.gameEnded:
            self.main()

    #Is the main game loop. When the game ends, it returns to startGame which then ends
    def main(self) -> None:
        while not self.gameEnded:
            #Start of Turn
            if self.testingPhase:
                print(f"Player {self.activePlayer + 1} turn started")
            self.startTurn() 
            self.chooseAction() #Waits for input

            #End of Turn
            if self.testingPhase:
                print(f"Player {self.activePlayer + 1} End Phase started")
            if str(input()) == "end":
                self.endGame()#"Test",1)
            if not self.playerHand[self.activePlayer]:
                if "Clawed Nightmare" in self.playerMonsters[self.activePlayer]:
                    first = int(input())
                    second = int(input())
                    self.pullCard(self.activePlayer,first)
                    self.pullCard(self.activePlayer,second)
                if "Goretelodont" in self.playerMonsters[self.activePlayer]:
                    if askPlayer():
                        self.drawCard(self.activePlayer,3)
                if "Scavenger Griffin" in self.playerMonsters[self.activePlayer]:
                    self.stealHero(self.activePlayer)
            #All of this code (in the End of Turn section) MUST NOT cause anything to happen visually. It must run quickly before the game ends (if it does)
            #repeats while there is no winner in an outside function

    #All the "Standby Phase" Stuff
    def startTurn(self) -> None:
        #Reset the flags
        self.turnCount += 1
        self.globalModifier = 0
        (self.heroAbilityUsed[player].clear() for player in range(self.playerCount)) #This is probably easier if I just reassign it to []
        self.incrementPlayer()
        self.leaderAbilityUsed = False
        self.playerEffects[self.activePlayer].clear()
        self.leaderAbilityUsed = False
        self.nobleShamanUsed = False
        self.canModify = False
        self.activatedBanner = False
        self.hunterBanner = False
        self.dragalterModifier = [0,0]
        self.globalModifier = 0
        self.muscipulaRex = False
        self.AP = 3
        if "Mega Slime" in self.playerMonsters[self.activePlayer]: self.AP += 1

        if self.testingPhase:
            print("Turn Number:", self.turnCount)
            #if turnCount > 1:
                #print(f"Start of turn effect: {self.playerLeaders[self.activePlayer]["Start of Turn"]}")
        #Reset the unicorn tracker and then allows you to choose who to copy
        self.unstableUnicornTarget[self.activePlayer] = self.activePlayer
        if (Leaders[self.playerLeaders[self.activePlayer]]["Start of Turn"] and self.turnCount != 0): #Only for the KickStarter leaders and Individual Exclusive leaders
            self.leaderTypeSwitch(self.activePlayer,self.playerCount)
            if self.testingPhase:
                print(f"{self.playerLeaders[self.activePlayer]}: {self.leaderCurrentType[self.activePlayer]}")
        for hero in range(0,len(self.playerHeroes[self.activePlayer])): #setup stuff, to make it easier
            if len(self.heroAbilityUsed[self.activePlayer]) <= hero: self.heroAbilityUsed[self.activePlayer].append(False)
            else: self.heroAbilityUsed[self.activePlayer][hero] = False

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
        print(f"Active Player: {self.activePlayer + 1}")
        while self.AP > 0 and not self.gameEnded:
            print(self.playerHand[self.activePlayer])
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
                    self.attack(self.activePlayer)
                case "leader":
                    self.activateLeaderAbility()
                case "play":
                    index: int = int(input())
                    index -= 1
                    self.playFromHand(index, Cards[self.playerHand[self.activePlayer][index]]["Card Type"])
                case "dt":
                    index: int = int(input())
                    index -= 1
                    print(Cards[self.playerHand[self.activePlayer][index]]["Description"])
                case "field":
                    print(f"Heroes: {self.playerHeroes[self.activePlayer]}")
                    print(f"Items: {self.heroItems[self.activePlayer]}")
                case "gy":
                    print(self.discardPile)
                case "monster":
                    print(self.monsterField)
                case "stop":
                    self.endGame()
                    return
                case "exit":
                    self.endGame()
                    return

    def playFromHand(self, card: int, cardClass: int) -> None:
        print(f"Active: {self.activePlayer + 1}")
        match(cardClass):
            case cardType.Hero:
                self.playHero(card, self.activePlayer)
            case cardType.Magic:
                target = int(input(targetStr))
                self.playMagic(card, target)
            case cardType.Item:
                target = int(input(targetStr))
                index = int(input())
                self.playItem(index, card, target)
        if self.testingPhase:
            print(self.playerHand[self.activePlayer])

    def activateLeaderAbility(self) -> None:
        leader=self.playerLeaders[self.activePlayer]
        #Sets the Unicorn's ability to whatever it copied at the start of the turn
        if leader == "Unstable Unicorn":
            leader = self.playerLeaders[(self.unstableUnicornTarget[self.activePlayer])]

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
                        if self.testingPhase: self.discardPile.append(self.playerHand[0].pop(0))
                        else: self.discardSpecific(self.activePlayer,cardType.Magic,1)
                        self.drawCard(self.activePlayer,3)
                        self.leaderAbilityUsed = True

    def activateBanner(self):
        banner = self.playerBanners[self.activePlayer]
        if not self.activatedBanner:
            match(banner):
                case "Bard Banner":
                    self.discardSpecific(self.activePlayer)
                    self.activateHeroAbility(self.activePlayer,int(input()))
                case "Berserker Banner":
                    self.discardSpecific(self.activePlayer,count=3)
                    self.attack(self.activePlayer,True)
                case "Druid Banner":
                    self.discardSpecific(self.activePlayer,count=2)
                    self.drawCard(self.activePlayer,2)
                case "Fighter Banner":
                    self.discardSpecific(self.activePlayer,count=2)
                    self.destroy(chooseHero(),choosePlayer(),self.activePlayer)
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
                    self.stealHero(self.activePlayer)
                case "Warrior Banner":
                    self.discardSpecific(self.activePlayer)
                    self.playItem(int(input()),index,self.activePlayer)
                case "Wizard Banner":
                    self.discardSpecific(self.activePlayer)
                    self.playItem(int(input()),index,self.activePlayer)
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
                    self.playItem(chooseHero(), index, target)
    
    def drawMonsterCard(self,count: int = 1) -> None:
        for i in range(2,2-count,-1):
            self.monsterField[i] = monsterDeck.pop()

    def trade(self, index: int, target: int, selfTarget: int, active: int) -> None:
        #Swap the heroes
        self.playerHeroes[target][index],self.playerHeroes[self.activePlayer][selfTarget] = self.playerHeroes[self.activePlayer][selfTarget],self.playerHeroes[target][index]
        #Swap the items
        self.heroItems[target][index],self.heroItems[self.activePlayer][selfTarget] = self.heroItems[self.activePlayer][selfTarget],self.heroItems[target][index]

    def attack(self, player: int, dontLoseAP: bool = False) -> None:
        #TODO you can technically attack when it isn't your turn, so the function needs to require a player input. 
        #This happens when Saffyre Phoenix activates and plays a hero. What a stupid card.
        #dontLoseAP is for the one or two cards that immediately cause you to attack a monster.
        if self.AP < 2 and not dontLoseAP:
            print("Not enough AP")
            return
        monster = chooseMonster()
        if not self.checkAtkRequirements(self.monsterField[monster]) and not "Nimble Gray" in self.playerEffects[player]:
            print("Doesn't meet Party Requirements")
            return
        if not dontLoseAP:
            self.AP -= 2
        diceRoll = self.rollDice(player)
        diceRoll += (self.playerLeaders[player] == "Divine Arrow" or (self.playerLeaders[player] == "Unstable Unicorn" and self.playerLeaders[self.unstableUnicornTarget[player]] == "Divine Arrow"))
        if "Reptilian Ripper" in self.playerMonsters[player]:
            diceRoll += 2
        if "Ancient Megashark" in self.playerMonsters[player]:
            diceRoll += 1
        if "Critical Fang" in self.playerEffects[player]:
            diceRoll += 4
        for i in range(0,self.playerCount): #Checks all player parties
            if i == player: #Don't apply the negative to yourself
                continue
            if "Chitin Scourge" in self.playerMonsters[i]:
                diceRoll -= 1
        if not self.hunterBanner and "Hunter Banner" in self.playerBanners[player]:
            if bool(input()):
                diceRoll += 1
                self.hunterBanner = True
        diceRoll += self.modifier(diceRoll, True)
        print(f"Rolled a: {diceRoll}")
        if diceRoll >= Monsters[self.monsterField[monster]]["Win Roll"]:
            effect = Monsters[self.monsterField[monster]]["Win Effect"]
        elif diceRoll <= Monsters[self.monsterField[monster]]["Lose Roll"]:
            effect = Monsters[self.monsterField[monster]]["Lose Effect"]
        else:
            effect = monsterRollEffect.noEffect
        if self.testingPhase:
            print(f"Effect: {effect}")
        if self.playerLeaders[player] == "Rhythmic Archer" or self.playerLeaders[self.unstableUnicornTarget[player]] == "Rhythmic Archer":
            if effect != monsterRollEffect.slay:
                self.drawCard(player)
        if effect == monsterRollEffect.noEffect: #Break early for optimization hopefully
            return
        
        match(effect):
            case monsterRollEffect.slay:
                if len(self.playerMonsters[player]) < 2:
                    #Doesn't check if the leader is Unstable Unicorn because it will point to itself if it isn't Unicorn, because only Unicorn can change it
                    if self.playerLeaders[player] == "Raging Manticore" or self.playerLeaders[self.unstableUnicornTarget[player]] == "Raging Manticore":
                        self.drawCard(player,2)
                    #Copy the card to the player's field and then replace it with one from the Deck
                    print(f"Monster attacked: {self.monsterField[monster]}")
                    self.playerMonsters[player].append(self.monsterField[monster])
                    print(f"Player {player}'s Monsters: {self.playerMonsters[player]}")
                    if self.testingPhase:
                        print(f"{self.monsterField[monster]} was slain by Player {player}")
                    self.monsterField[monster] = monsterDeck.pop()
                    if self.testingPhase:
                        print(f"Monsters: {self.monsterField}")
                else:
                    self.endGame()#"Monsters",player)
            case monsterRollEffect.discard:
                self.discardSpecific(player)
            case monsterRollEffect.discardTwo:
                self.discardSpecific(player,count=2)
            case monsterRollEffect.discardHand:
                self.discardHand(player)
            case monsterRollEffect.sacrifice:
                self.sacrifice(player)
            case monsterRollEffect.sacrificeTwo:
                self.sacrifice(player,count=2)

    def useHeroAbility(self,hero,player) -> None:
        match Cards[hero]["Effect"]:
            case cardEffect.BadAxe:
                index = chooseHero()
                self.destroy(index, self.choosePlayer(), player)
            case cardEffect.PullCard:
                target = self.choosePlayer()
                if self.pullCard(player,target):
                    self.pullCard(player,target)
            case cardEffect.BearyWise:
                self.allPlayersDiscard(hitSelf = False)
                for i in range(self.playerCount,1,-1):
                    print(self.discardPile[-i])
                index = chooseGY()
                self.playerHand[player].append(self.discardPile.pop(-index))
            case cardEffect.ForceDiscard:
                self.discardSpecific(count=2,target=self.choosePlayer(),canCancel=False)
            case cardEffect.PanChucks:
                self.drawCard(player,2)
                #Two separate variables is more efficient than a list
                firstDraw = self.playerHand[player][-2] 
                secondDraw = self.playerHand[player][-1]
                if self.testingPhase:
                    print(f"Drew {firstDraw} and {secondDraw}")
                if Cards[firstDraw]["Effect"] == cardEffect.Challenge:
                    self.revealCard(-2,player)
                    self.destroy(chooseHero(),self.choosePlayer(),player)
                elif Cards[secondDraw]["Effect"] == cardEffect.Challenge:
                    self.revealCard(-1,player)
                    self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.QiBear:
                count = int(input())
                if count > len(self.playerHand[player]):
                    count = len(self.playerHand[player])
                self.discardSpecific(player,count=count,canCancel=True)
                for i in range(0,count):
                    self.destroy(chooseHero(),self.choosePlayer(),player)
                #discard up to 3, pop hero for each
            case cardEffect.ToughTeddy:
                #Every player owning a fighter discards
                for i in range(0,self.playerCount):
                    if i == player:
                        continue
                    if len(self.playerHand[i]) > 0:
                        hasFighter = False
                        for j in range(0,len(self.playerHeroes[i])):
                            if Cards[self.playerHeroes[i][j]]["Class"] == heroClass.Fighter:
                                hasFighter = True
                                continue
                        if hasFighter:
                            self.discardSpecific(i)
            case cardEffect.DodgyDealer:
                target = int(input(targetStr))
                self.tradeHands(player,targetTwo=target)
            case cardEffect.FuzzyCheeks:
                self.drawCard(player)
                self.playCards(player,type = cardType.Hero)
            case cardEffect.GreedyCheeks:
                return
            case cardEffect.LuckyBucky:
                if self.pullCard(player,self.choosePlayer(),cardType.Hero):
                    if askPlayer():
                        self.playHero(-1,player,False)
            case cardEffect.MellowDee:
                self.drawCard(player)
                if Cards[self.playerHand[player][-1]]["Card Type"] == cardType.Hero:
                    if askPlayer():
                        self.playHero(-1,player,False)
            case cardEffect.TipsyTootie:
                index = int(input())
                selfIndex = int(input())
                self.trade(index, self.choosePlayer(), selfIndex, player)
            case cardEffect.CalmingVoice:
                self.playerEffects[player].append("Calming Voice")
            case cardEffect.HolyCurselifter:
                index = int(input())
                self.playerHand[player].append(self.heroItems[player][index])
                self.heroItems[player][index] = "None"
            case cardEffect.IronResolve:
                self.playerEffects[player].append("Iron Resolve")
            case cardEffect.MightyBlade:
                self.playerEffects[player].append("Mighty Blade")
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
                if Cards[self.playerHand[player][-1]]["Card Type"] == cardType.Item:
                    indices.append(-1)
                if Cards[self.playerHand[player][-2]]["Card Type"] == cardType.Item:
                    indices.append(-2)
                if len(indices) == 1:
                    finalIndex = indices[0]
                elif len(indices) == 2:
                    if int(input()):
                        finalIndex = -1
                    else:
                        finalIndex = -2
                if len(indices) > 0:
                    self.playItem(chooseHero(), finalIndex,player)
            case cardEffect.SeriousGrey:
                self.destroy(chooseHero(),self.choosePlayer(),player)
                self.drawCard(player=player)
            case cardEffect.SharpFox:
                target = self.choosePlayer()
                for i in range(0,len(self.playerHand[target])):
                    print(self.playerHand[target][i]) #Reveal
            case cardEffect.Wildshot:
                self.drawCard(player,3)
                self.discardSpecific(player,count=1)
            case cardEffect.WilyRed:
                count = 7 - len(self.playerHand[player])
                self.drawCard(player,count)
            case cardEffect.Meowzio:
                target = self.choosePlayer()
                self.pullCard(player,target)
                self.stealHero(player,target)
            case cardEffect.PlunderingPuma:
                target = self.choosePlayer()
                self.pullCard(player,target)
                self.pullCard(player,target)
                self.drawCard(player=target)
            case cardEffect.Shurikitty:
                self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.SilentShadow:
                target = self.choosePlayer()
                for i in range(0,len(self.playerHand[target])):
                    print(self.playerHand[target][i]) #Reveal
                index = int(input())
                self.playerHand[player].append(self.playerHand[target].pop(index))
            case cardEffect.SlipperyPaws:
                target = self.choosePlayer()
                self.pullCard(player,target)
                self.pullCard(player,target)
                self.discardSpecific(target=player)
            case cardEffect.SmoothMimimeow:
                for i in range(0,self.playerCount):
                    if i == player: #Skip the player that activated the effect
                        continue
                    if len(self.playerHand[i]) > 0:
                        hasThief = False
                        for j in range(0,len(self.playerHeroes[i])):
                            if Cards[self.playerHeroes[i][j]]["Class"] == heroClass.Thief:
                                hasThief = True
                                continue
                        if hasThief:
                            self.pullCard(player,i)
            case cardEffect.BunBun:
                self.searchDiscard(player,cardType.Magic)
            case cardEffect.Fluffy:
                self.destroy(chooseHero(),self.choosePlayer(),player)
                self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.Hopper:
                self.sacrifice(self.choosePlayer())
            case cardEffect.Snowball:
                self.drawCard(player)
                if Cards[self.playerHand[player][-1]]["Card Type"] == cardType.Magic:
                    if askPlayer():
                        self.playMagic(-1,player)
                        self.drawCard(player)
            case cardEffect.Spooky:
                for i in range(0,self.playerCount):
                    if i == player:
                        continue
                    if self.playerHeroes[i]:
                        self.sacrifice(i)             
            case cardEffect.Whiskers:
                self.stealHero(player)
                self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.Wiggles:
                hasHero = False
                for i in range(0,self.playerCount):
                    if len(self.playerHeroes[i]) > 0:
                        hasHero = True
                        break
                if not hasHero: return
                self.stealHero(player)
                self.activateHeroAbility(player,-1)
            case cardEffect.BigBuckley:
                self.attack(player,True)
            case cardEffect.BuckOmens:
                target = int(input())
                for i in range(0,len(self.playerHand[target])):
                    print(self.playerHand[target][i])
                index = int(input())
                self.playerHand[player].append(self.playerHand[target].pop(index))
                self.playHero(-1,player,False)
            case cardEffect.DoeFallow:
                self.sacrifice(player)
                count = 7-len(self.playerHand[player])
                self.drawCard(player,count)
            case cardEffect.Maegisty:
                self.playerEffects[player].append("Maegisty")
            case cardEffect.MagusMoose:
                self.searchDiscard(player, cardType.Hero)
                if askPlayer():
                    self.playHero(-1,player,False)
            case cardEffect.Majestelk:
                self.sacrifice(player)
                self.playerEffects[player].append("Majestelk")
            case cardEffect.Stagguard:
                self.playerEffects[player].append("Stagguard")
            case cardEffect.BlindingBlade:
                target = self.choosePlayer()
                for i in range(0,len(self.heroItems[target])):
                    if self.playerHand[player] != "None":
                        self.playerHand[player].append(self.heroItems[target][i])
                    self.heroItems[target][i] = "None"
            case cardEffect.CriticalFang:
                self.playerEffects[player].append("Critical Fang")
            case cardEffect.HardenedHunter:
                count = 0
                for i in range(0,self.playerCount):
                    if i == player:
                        continue
                    count += len(self.playerMonsters[i])
                self.drawCard(player,count)
            case cardEffect.LootingLupo:
                self.drawCard(player,len(self.heroItems[player]))
            case cardEffect.SilentShield:
                self.playerEffects[player].append("Silent Shield")
            case cardEffect.TenaciousTimber:
                for i in range(0,len(self.playerMonsters[player])):
                    self.stealHero(player)
            case cardEffect.WolfgangPack:
                self.globalModifier += len(self.playerHeroes[player]) - 1
            case cardEffect.Annihilator:
                self.searchDiscard(player, cardType.Challenge)
            case cardEffect.BrawlingSpirit:
                for i in range(0,self.playerCount):
                    if len(self.playerHeroes[i]) > 2:
                        self.sacrifice(i)
            case cardEffect.GruesomeGladiator:
                for i in range(0,self.playerCount):
                    if i == player:
                        continue
                    self.pullCard(player,i,revealHand=True)
            case cardEffect.Meowntain:
                self.sacrifice(player)
                self.globalModifier += 5
            case cardEffect.RabidBeast:
                count = int(input())
                if count > len(self.playerHeroes[player]): count = len(self.playerHeroes[player])
                for i in range(0,count):
                    self.sacrifice(player)
                    self.destroy(chooseHero(),self.choosePlayer(),player)
            case cardEffect.RoaryalGuard:
                chosenClass = chooseClass()
                for i in range(0,self.playerCount):
                    for j in range(len(self.playerHeroes[i])-1,0,-1):
                        if Cards[self.playerHeroes[i][j]]["Class"] == chosenClass:
                            self.playerHand[i].append(self.playerHeroes[i].pop(j))
                            if self.heroItems[i][j] == "None": self.heroItems[i].pop(j)
                            else: self.discardPile.append(self.heroItems[i].pop(j))
            case cardEffect.ViciousWildcat:
                index = int(input())
                self.playerMonsters[player].append(self.monsterField[index])
                self.monsterField[index] = monsterDeck.pop()
                self.AP = 0
            case cardEffect.UnbridledFury:
                heroDestroyed = self.destroy(chooseHero(),self.choosePlayer(),player)
                if heroDestroyed != "" and Cards[heroDestroyed]["Class"] == heroClass.Berserker:
                    self.AP += 1
            case cardEffect.BarkHexer:
                self.allPlayersDiscard(True)
                self.allPlayersDiscard(False)
            case cardEffect.BeholdenRetriever:
                self.sacrifice(player)
                self.searchDiscard(player,cardType.Item,cardType.Hero)
            case cardEffect.BoneCollector:
                index = int(input())
                if self.heroItems[player][index] == "None": self.heroItems[player].pop(index)
                else: self.discardPile.append(self.heroItems[player].pop(index))
                self.searchDiscard(player, cardType.Hero)
                self.playHero(-1,player,False)
            case cardEffect.BostonTerror:
                target = self.choosePlayer()
                if bool(input()):
                    self.pullCard(player,target)
                else:
                    self.searchDiscard(player)
                    self.searchDiscard(player)
            case cardEffect.GrimPupper:
                for i in range(0,self.playerCount):
                    self.sacrifice(i)
            case cardEffect.HollowHusk:
                self.pullCard(player,self.choosePlayer(),cardType.Magic,True)
                if bool(input()):
                    self.playMagic(-1,player)
            case cardEffect.PerfectVessel:
                index = self.playerHeroes[player].index("Perfect Vessel")
                self.sacrifice(player, forcedIndex = index)
                if self.heroItems[player][index] == "None": self.heroItems[player].pop(index)
                else: self.discardPile.append(self.heroItems[player].pop(index))
                self.stealHero(player)
            case cardEffect.ShadowSaint:
                self.discardSpecific(player,cardType.Modifier)
                self.canModify = False
            case cardEffect.Dragalter:
                self.discardSpecific(player,cardType.Modifier)
                self.playerEffects[player].append("Dragalter")
                self.dragalterModifier = [Cards[self.discardPile[-1]]["Negative Effect"],Cards[self.discardPile[-1]]["Positive Effect"]]
            case cardEffect.Dystortivern:
                target = chooseHero()
                self.playerLeaders[player],self.playerLeaders[target] = self.playerLeaders[target],self.playerLeaders[player]
            case cardEffect.Extraga:
                for i in range(0,self.playerCount):
                    for j in range(len(self.playerHeroes[i])-1,0,-1):
                        if Cards[self.playerHeroes[i][j]]["Class"] == heroClass.Sorcerer:
                            self.playerHand[i].append(self.playerHeroes[i].pop(j))
                            if self.heroItems[i][j] == "None": self.heroItems[i].pop(j)
                            else: self.discardPile.append(self.heroItems[i].pop(j))
            case cardEffect.Luut:
                target = self.choosePlayer()
                index = chooseHero()
                destination = chooseHero()
                self.heroItems[player][destination],self.heroItems[target][index] = self.heroItems[target][index],"None"
            case cardEffect.Mirroryu:
                index = chooseHero()
                self.useHeroAbility(self.playerHeroes[player][index],player)
            case cardEffect.Oracon:
                target = self.choosePlayer()
                if self.pullCard(player,target,cardType.Modifier):
                    self.sacrifice(target)
            case cardEffect.Renovern:
                self.searchDiscard(player, cardType.Item)
                self.playItem(chooseHero(), -1, player)
            case cardEffect.Shamanaga:
                self.searchDiscard(player, cardType.Hero)
                self.playHero(-1,player,False)
                self.sacrificeSpecific(player)
            case cardEffect.Smok:
                self.drawCard(player,2)
                if Cards[self.playerHand[player][-1]]["Card Type"] == cardType.Magic or Cards[self.playerHand[player][-2]]["Card Type"] == cardType.Magic:
                    self.AP += 1
            case cardEffect.Bearserker:
                target = self.choosePlayer()
                self.discardHand(target)
                self.drawCard(target,3)
            case cardEffect.ComplexIllusion:
                self.drawCard(player,2)
                if Cards[self.playerHand[player][-1]]["Card Type"] == cardType.Modifier or Cards[self.playerHand[player][-2]]["Card Type"] == cardType.Modifier:
                    self.AP += 1 #Reveal Card
            case cardEffect.Enchantler:
                count = int(input())
                if count > len(self.playerHand[player]): count = len(self.playerHand[player])
                self.discardSpecific(count=count,target=player)
                self.globalModifier += 2*count
            case cardEffect.Hamlet:
                for i in range(self.playerCount+1,1,-1):
                    for j in range(0,len(self.playerHeroes[i])):
                        if (self.playerHeroes[i][j] != "Hamlet" and i != player) and Cards[self.playerHeroes[i][j]]["Class"] == heroClass.Bard:
                            self.playerHand[i].append(self.playerHeroes[i].pop(j))
                            if self.heroItems[i][j] != "None":
                                self.playerHand[i].append(self.heroItems[i].pop(j))
                            else:
                                self.heroItems[i].pop(j)
            case cardEffect.Hoodwink:
                target = self.choosePlayer()
                index = chooseHero()
                secondTarget = self.choosePlayer()
                secondIndex = chooseHero()
                self.heroItems[target][index],self.heroItems[secondTarget][secondIndex] = self.heroItems[secondTarget][secondIndex],self.heroItems[target][index]
            case cardEffect.PurringBandit:
                for i in range(0,self.playerCount):
                    if i == player:
                        continue
                    if len(self.playerHand[i]) > len(self.playerHand[player]):
                        self.pullCard(player,i)
            case cardEffect.NimbleGray:
                self.playerEffects[player].append("Nimble Gray")
            case cardEffect.Mimi:
                self.useHeroAbility(self.playerHeroes[self.choosePlayer()][chooseHero()], player)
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
                self.stealHero(player)
            case cardEffect.PullAndPlay:
                self.pullCard(player, self.choosePlayer(), Cards[hero]["Search Target"], True)
            case cardEffect.Play2:
                self.playCards(player,2,type=Cards[hero]["Search Target"])

    def activateHeroAbility(self, player: int, index: int, summoned: bool = False) -> None:
        if self.heroAbilityUsed[player][index] and self.heroItems[player][index] != "Bottomless Bag":
            if self.testingPhase:
                print("Ability already activated this turn")
            return
        if self.heroItems[player][index] == "Sealing Key":
            return
        if (self.AP < 1 or (self.AP < 2 and self.heroItems[player][index] == "Soulbound Grimoire")) and not summoned:
            print("No AP")
            return
        if not summoned:
            if self.heroItems[player][index] == "Soulbound Grimoire":
                self.AP -= 1
            self.AP -= 1
        
        self.heroAbilityUsed[player][index] = True
        diceRoll = self.rollDice(player,index) #includes item buffs
        #card = self.playerHeroes[player][index]
        #print(f"Required: {Cards[card]["Effect Roll"]}")
        if not "Fierce Panguardian" in self.playerEffects[player]:
            diceRoll += self.modifier(diceRoll)
        if self.heroItems[player][index] == "Goblet of Caffeination" and diceRoll < Cards[self.playerHeroes[player][index]]["Effect Roll"]: 
            if askPlayer():
                self.discardPile.append(self.heroItems[player][index])
                self.heroItems[player][index] = "None"
                diceRoll = self.rollDice(player,index)
                if not "Fierce Panguardian" in self.playerEffects[player]:
                    diceRoll += self.modifier(diceRoll)
        print(self.playerHeroes[player][index])
        if diceRoll >= Cards[self.playerHeroes[player][index]]["Effect Roll"]:
            #Leaders
            if self.playerLeaders[player] == "Veiled Raider" and diceRoll >= 12:
                self.stealHero(player)
            #Monsters
            if "Arctic Aries" in self.playerMonsters[player]:
                self.drawCard(player=player)
            #Items
            if self.heroItems[player][index] == "Suspiciously Shiny Coin":
                self.discardSpecific(player)
            self.useHeroAbility(self.playerHeroes[player][index],player)
        elif self.heroItems[player][index] != "None": #If it has an item, run the item checks
            #Items
            if self.heroItems[player][index] == "Particularly Rusty Coin":
                self.drawCard(player,1)
            elif self.heroItems[player][index] == "Temporal Hourglass":
                self.AP += 1
            elif self.heroItems[player][index] == "Silver Lining":
                self.playerEffects[player].append("Silver Lining")
            elif self.heroItems[player][index] == "Dragon's Bile":
                self.sacrifice(target=player)
        #Leaders
        if self.playerLeaders[player] == "Mystical Maestro" and diceRoll <= 4:
            self.drawCard(player=player)
        if "Reef Ripper" in self.playerMonsters[player] and diceRoll < Cards[self.playerHeroes[player][index]]["Effect Roll"]:
            self.drawCard(player=player)
        #TODO Here to Sleigh: Freshly Sharpened Skates / Milk and Cookies

    def playMagic(self, index: int, target: int) -> None: #Play a magic card from your hand. Target is who it's used on
        self.AP -= 1 #No need to check AP, because if it is 0, it will go to the next player

        #The effects of the magic cards
        match(Cards[self.playerHand[target][index]]["Effect"]):
            case cardEffect.CallToTheFallen:
                self.searchDiscard(target,cardType.Hero)
            case cardEffect.CriticalBoost:
                self.drawCard(target,3)
                self.discardSpecific(target)
            case cardEffect.DestructiveSpell:
                self.discardSpecific(target)
                self.destroy(chooseHero(),self.choosePlayer(),self.activePlayer)
            case cardEffect.EnchantedSpell:
                self.globalModifier += 2
            case cardEffect.EntanglingTrap:
                self.discardSpecific(target,count=2)
                self.stealHero(target)
            case cardEffect.ForcedExchange:
                selfIndex = int(input())
                target = int(input(targetStr))
                self.trade(index,self.choosePlayer(),selfIndex, self.activePlayer)
                return
            case cardEffect.ForcefulWinds:
                for j in range(self.playerCount+1,1,-1):
                    for i in range(0,len(self.heroItems[j])):
                        if self.playerHand[j] != "None":
                            self.playerHand[j].append(self.heroItems[j][i])
                        self.heroItems[j][i] = "None"
            case cardEffect.WindsOfChange:
                player = self.choosePlayer()
                item = chooseHero()
                self.playerHand[player].append(self.heroItems[player][item])
                self.heroItems[player][item] = "None"
                self.drawCard(target)
            case cardEffect.BeastCall:
                for i in range(0,3):
                    monsterDeck.insert(0,self.monsterField[i])
                    self.monsterField[i] = monsterDeck.pop()
                self.AP += 1
            case cardEffect.RapidRefresh:
                self.discardHand(target)
                self.drawCard(target,4)
            case cardEffect.LightningLabrys:
                count = int(input())
                if count > len(self.playerHand[self.activePlayer]):
                    count = len(self.playerHand[self.activePlayer])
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
                for i in range(0,len(self.heroItems[target])):
                    self.globalModifier += 2 * (self.heroItems[target][i]!="None")
            case cardEffect.synergyBoost:
                chosenClass = chooseClass()
                for i in range(0,len(self.playerHeroes[target])):
                    self.globalModifier += 2*(Cards[self.playerHeroes[target][i]]["Class"] == chosenClass)

        #All the stuff that happens after casting
        self.discardPile.append(self.playerHand[target].pop(index))

        if self.playerLeaders[self.activePlayer] == "Cloaked Sage":
            self.drawCard(self.activePlayer) #TODO This should be changed to whatever player activates the effect. this is a wip
        if "Voltclaw Lion" in self.playerMonsters[target]:
            self.drawCard(target)

    def playItem(self, heroIndex: int, handIndex: int, target: int) -> None:
        self.AP -= 1 #No need to check AP, because if it is 0, it will go to the next player
        #TODO make it so that when Saffyre Phoenix plays a hero that instantly plays an item, it uses that player instead of active
        item = self.playerHand[self.activePlayer][handIndex]
        if self.heroItems[target][heroIndex] != "None":
            if self.testingPhase:
                print("An Item is already equipped")
            return
        if not "Warworn Owlbear" in self.playerMonsters[target]:
            if self.challenge(): #If you lose the challenge, your item gets popped
                self.discardPile.append(self.playerHand[self.activePlayer].pop(handIndex))
                return
        self.heroItems[target][heroIndex] = item
        if item == "Morph Mask":
            roll = randint(1,6) #rollDie()
            match(roll):
                case 1: self.maskClass[target][heroIndex] = heroClass.Fighter
                case 2: self.maskClass[target][heroIndex] = heroClass.Ranger
                case 3: self.maskClass[target][heroIndex] = heroClass.Thief
                case 4: self.maskClass[target][heroIndex] = heroClass.Guardian
                case 5: self.maskClass[target][heroIndex] = heroClass.Ranger
                case 6: self.maskClass[target][heroIndex] = heroClass.Wizard
        elif item == "Chaos Mask":
            roll = randint(1,6) + randint(1,6)
            match(roll):
                case 1 | 2 | 3: self.maskClass[target][heroIndex] = heroClass.Warrior
                case 4 | 5 | 6: self.maskClass[target][heroIndex] = heroClass.Druid
                case 7 | 8 | 9: self.maskClass[target][heroIndex] = heroClass.Berserker
                case 10 | 11 | 12: self.maskClass[target][heroIndex] = heroClass.Necromancer
        elif item == "Prism Mask":
            self.maskClass[target][heroIndex] = chooseClass()

        self.discardPile.append(self.playerHand[self.activePlayer][handIndex])
        if "Wicked Sea Serpent" in self.playerMonsters[target]:
            self.drawCard(target)
        #Check if you won after equipping a class changing item
        if Cards[item]["Effect"] == cardEffect.Mask: self.getPartyCounts(target)
        self.playerHand[self.activePlayer].pop(handIndex)

    def playHero(self,index,player,loseAP: bool = True) -> None:
        if loseAP:
            self.AP -= 1
            print(self.AP)
        if self.challenge(): 
            self.discardPile.append(self.playerHand[player].pop(index))
            return

        if self.gamemode == 1 or (self.gamemode == 2 and len(self.playerHeroes[player]) < 5):
            self.playerHeroes[player].append(self.playerHand[player].pop(index))
            self.heroAbilityUsed[player].append(False)
            self.heroItems[player].append("None")

        elif self.gamemode == 2 and len(self.playerHeroes[player]) == 5:
            tribute = chooseHero()
            #Remove the old cards
            self.discardPile.append(self.playerHeroes[player][tribute])
            if self.heroItems[player][tribute] != "None":
                self.discardPile.append(self.heroItems[player][tribute])

            #Play the new cards
            self.playerHeroes[player][tribute] = self.playerHand[player][index]
            self.playerHand[player].pop(index)
            self.heroAbilityUsed[player][tribute] = False
        
        if len(self.heroItems[player]) < len(self.playerHeroes[player]): #Expands self.heroItems list to match the self.playerHeroes length
            self.heroItems[player].append("None")
        if self.testingPhase: print(f"Items: {self.heroItems[player]}")
        self.activateHeroAbility(player,len(self.playerHeroes[player])-1,True)

        self.getPartyCounts(player) #Check if the player won by playing the last class needed

    def challenge(self) -> bool: #Returns false if the challenger fails, true if the challenger wins
        player = 0

        #Quickly find who hs a challenge - TODO refactor this into one loop
        hasChallenge: list = []
        for i in range(0,self.playerCount):
            if i != self.activePlayer and self.hasCardEffect(cardEffect.Challenge,i):
                hasChallenge.append(i)

        for i in range(0,len(hasChallenge)):
            if askPlayer():
                self.discardSpecific(hasChallenge[i],cardType.Challenge)
                player = hasChallenge[i]
                break
        print(f"Player: {player}")
        if player == 0: return False #Breaks if no one challenges

        #Challenge roll modifiers
        mainRoll = self.rollDice(self.activePlayer)
        challengeRoll = self.rollDice(player)
        if self.playerLeaders[self.activePlayer] == "Fist of Reason":
            mainRoll += 2
        if self.playerLeaders[player] == "Fist of Reason":
            challengeRoll += 2
        if self.playerLeaders[player] == "Fierce Panguardian":
            self.playerEffects[player].append("Fierce Panguardian")
        if "Bloodwing" in self.playerMonsters[self.activePlayer]:
            self.discardSpecific(target=player)
        mainRoll += "Titan Wyvern" in self.playerMonsters[self.activePlayer]
        challengeRoll += "Titan Wyvern" in self.playerMonsters[player]

        #Takes modifiers for both rolls because some modifiers have a stronger negative/positive so you would rather use it on the other roll
        mainRoll += self.modifier(mainRoll)
        challengeRoll += self.modifier(challengeRoll) 

        # Ideally, both rolls are displayed and every player is asked once if they want to use a modifier, then they choose which one to modify
        if "Possessed Plush" in self.playerMonsters[player]:
            self.drawCard(player=player)
        if mainRoll > challengeRoll:
            return False
        return True

    def modifier(self, currentRoll: int, isAttacking: bool = False) -> int: #Current Roll is used for the +/- 4 Warriors and Druids modifier
        count: int = 0
        netModifier = 0

        if not askAllToModifyOrChallenge:
            listPlayers: list[int] = self.hasModifier()
            for i in range(0,len(listPlayers)):
                if askPlayer(useModifier):
                    netModifier += self.playModifier(listPlayers[i], currentRoll, isAttacking)
                    count += 1
                    if i != self.activePlayer and "Abyss Queen" in self.playerMonsters[self.activePlayer]:
                        netModifier += 1
        else:
            for i in range(0,self.playerCount):
                if askPlayer(output=useModifier):
                    netModifier += self.playModifier(i, currentRoll, isAttacking)
                    count += 1
                    if i != self.activePlayer and "Abyss Queen" in self.playerMonsters[self.activePlayer]:
                        netModifier += 1

        if netModifier != 0:
            for i in range(0,self.playerCount):
                if "Crowned Serpent" in self.playerMonsters[i]:
                    self.drawCard(player = i)
        for i in range(0,self.playerCount):
            if "Crowned Serpent" in self.playerMonsters[i]:
                self.drawCard(i,count)
        #TODO add Dragalter's effects
        # if "Dragalter" in self.playerEffects[player]:
        #     if bool(input()):
        #         netModifier += dragalterModifier[1]
        #     else:
        #         netModifier -= dragalterModifier[0]
        return netModifier

    def sacrificeSpecific(self, target: int, index: int = -1):
        hasHero = False #in hand
        if "Dragon Wasp" in self.playerMonsters[target]:
            if askPlayer():
                self.discardSpecific(count=2,target=target,canCancel=False)
                return
        if "Maegisty" in self.playerEffects[target]:
            self.playerHand[target].append(self.playerHeroes[target].pop(index))
            if self.heroItems[target][index] == "None": self.heroItems[target].pop(index)
            else: self.discardPile.append(self.heroItems[target].pop(index))
        else:
            self.discardPile.append(self.playerHeroes[target].pop(index))
            if self.heroItems[target][index] == "None": self.heroItems[target].pop(index)
            else: self.discardPile.append(self.heroItems[target].pop(index))

        for i in range(len(self.playerHeroes[target])-1,0,-1):
            if self.heroItems[target][i] == "Soul Tether":
                if "Maegisty" in self.playerEffects[target]:
                    self.playerHand[target].append(self.playerHeroes[target].pop(index))
                else:
                    self.discardPile.append(self.playerHeroes[target].pop(index))
                self.discardPile.append(self.playerHeroes[target].pop(i))

                if self.heroItems[target][index] == "None": self.heroItems[target].pop(index)
                else: self.discardPile.append(self.heroItems[target].pop(index))
        if self.WarriorsAndDruids:
            for i in range(0,self.playerCount):
                if "Feral Dragon" in self.playerMonsters[i]:
                    self.drawCard(player=i)
                    continue

        if "Wandering Behemoth" in self.playerMonsters[target]:
            self.drawCard(player=target)
        if "Doombringer" in self.playerMonsters[target]:
            self.searchDiscard(target)
        if "Saffyre Phoenix" in self.playerMonsters[target]:
            for i in range(0,len(self.playerHand[target])):
                if Cards[self.playerHand[target][i]]["Card Type"] == cardType.Hero:
                    hasHero = True
                    continue
            if hasHero:
                index, cancelled = chooseHand()
                if not cancelled:
                    self.playHero(index,target)

    def destroy(self, index, target, player, shurikitty: bool = False) -> str: 
        #index: index of hero in party, target: player you are destroying monster from, player: the player activating the destruction effect
        #Always pops item, but only pops item if it has Decoy Doll
        heroDestroyed = ""

        #Protects from destruction
        if "Mighty Blade" in self.playerEffects[target] or "Terratuga" in self.playerMonsters[target]: return heroDestroyed

        #Steals instead of destroying
        if "Corrupted Sabretooth" in self.playerMonsters[player] and self.canSteal(player,target): 
            self.playerHeroes[player].append(self.playerHeroes[target].pop(index))
            self.heroItems[player].append(self.heroItems[target].pop(index))
            return heroDestroyed
        
        #Protects the hero
        #Return to hand
        if "Maegisty" in self.playerEffects[target] and askPlayer(maegisty):
            self.playerHand[target].append(self.playerHeroes[target].pop(index))
            
            self.discardPile.append(self.heroItems[target].pop(index))
            self.heroAbilityUsed[target].pop(index)

        #Destroy Decoy Doll instead
        elif self.heroItems[target][index] == "Decoy Doll" and askPlayer(decoyDoll):
                self.discardPile.append(self.heroItems[target])
                self.heroItems[target][index] = "None"

        #It gets destroyed regularly
        else:
            heroDestroyed = self.playerHeroes[target][index]
            self.discardPile.append(self.playerHeroes[target].pop(index))
            if self.heroItems[target][index] == "None": self.heroItems[target].pop(index)
            else: self.discardPile.append(self.heroItems[target].pop(index))
            self.heroAbilityUsed[target].pop(index)

        #Check for Soul Tether to pop as well
        for i in range(0,len(self.playerHeroes[target])):
            if self.heroItems[target][i] == "Soul Tether":
                #Steals instead of destroying
                if "Corrupted Sabretooth" in self.playerMonsters[player] and self.canSteal(player,target): 
                    self.playerHeroes[player].append(self.playerHeroes[target].pop(index))
                    self.heroItems[player].append(self.heroItems[target].pop(index))
                    
                #Return to hand
                if "Maegisty" in self.playerEffects[player]:
                    self.playerHand[target].append(self.playerHeroes[target].pop(i))
                else:
                    self.discardPile.append(self.playerHeroes[target].pop(i))

                if self.heroItems[target][index] == "None": self.heroItems[target].pop(i)
                else: self.discardPile.append(self.heroItems[target].pop(i))

        #Draw a card when you destroy
        if self.playerLeaders[player] == "Brutal Bow":
            self.drawCard(player)

        #Draw if you have them in your party            
        if "Dracos" in self.playerMonsters[target]:
            self.drawCard(target)
        if "Wandering Behemoth" in self.playerMonsters[target]:
            self.drawCard(target)
        #else:
        return heroDestroyed

    def searchDiscard(self, player, cardType = cardType.Any, alternateCardType = cardType.Any) -> None:
        validTargets: list[int] = []
        if cardType != cardType.Any:
            for i in range(len(self.discardPile)-1,-1,-1):
                if Cards[self.discardPile[i]]["Card Type"] == cardType:
                    print(f"{i}, {self.discardPile[i]}")
                    validTargets.append(i)
        self.playerHand[player].append(self.discardPile.pop(validTargets[int(input())]))
    
    def sacrifice(self, target: int,heroClass=heroClass.NoClass, count: int = 1, forcedIndex: int = -1) -> None:
        hasHero = False #in hand
        #Discard 2 instead
        if "Dragon Wasp" in self.playerMonsters[target]:
            if askPlayer():
                self.discardSpecific(count=2,target=target,canCancel=False)
                return

        #When you are forced to sacrifice a specific hero. Does not check count
        if forcedIndex != -1:
            self.discardPile.append(self.playerHeroes[target].pop(forcedIndex))
        #When you aren't forced to sacrifice a specific hero. Checks for count
        else:
            for i in range(0,count):
                index = chooseHero()
                #Returns to hand instead of discard pile if in effect
                if "Maegisty" in self.playerEffects[target]: self.playerHand[target].append(self.playerHeroes[target].pop(index))
                else: self.discardPile.append(self.playerHeroes[target].pop(index))
                #Sends the equip card to the GY always
                if self.heroItems[target][index] == "None": self.heroItems[target].pop(index)
                else: self.discardPile.append(self.heroItems[target].pop(index))
                if target == self.activePlayer: self.heroAbilityUsed[self.activePlayer].pop(index)

            for i in range(0,len(self.playerHeroes[target])):
                if self.heroItems[target][i] == "Soul Tether":
                    if "Maegisty" in self.playerEffects[target]:
                        self.playerHand[target].append(self.playerHeroes[target].pop(index))
                    else:
                        self.discardPile.append(self.playerHeroes[target].pop(index))
                    self.discardPile.append(self.playerHeroes[target].pop(i))
                    if self.heroItems[target][index] == "None": self.heroItems[target].pop(i)
                    else: self.discardPile.append(self.heroItems[target].pop(i))

            if self.WarriorsAndDruids: #Redundency check for optimization
                for i in range(0,self.playerCount):
                    if "Feral Dragon" in self.playerMonsters[i]:
                        self.drawCard(player=i)
                        continue

        #Post Sacrifice Checks
        if "Doombringer" in self.playerMonsters[target]:
            for i in range(0,count):
                self.searchDiscard(target)
        if self.MonsterExpansion: #Redundency check for optimization
            if "Wandering Behemoth" in self.playerMonsters[target]:
                self.drawCard(target,count)
            if "Saffyre Phoenix" in self.playerHand[target]:
                hasHero = 0
                for i in range(0,len(self.playerHand[target])):
                    if Cards[self.playerHand[target][i]]["Card Type"] == cardType.Hero:
                        hasHero += 1
                if hasHero > count: hasHero = count #Make sure it doesn't start at a negative index
                for j in range(count-hasHero,count): #Asks as many times as you have heroes in hand up to the amount of heroes sacrificed
                    if hasHero:
                        if askPlayer():
                            index = int(input())
                            self.playHero(index,target)
                        else: #Lets you not be asked a million times if you don't want to play a hero
                            break

    def canSteal(self, player: int, target: int = 0):
        if target != 0 and not "Calming Voice" in self.playerEffects[target]:
            return True
        elif target != 0 and "Calming Voice" in self.playerEffects[target]:
            return False

        stealableHero = False
        for i in range(0,self.playerCount):
            if "Calming Voice" in self.playerEffects[i] or i == player:
                continue
            if len(self.playerHeroes[i]) > 0:
                stealableHero = True
                break
        return stealableHero

    def stealHero(self, player: int, target: int = 0) -> None:
        if not self.canSteal(player,target): return
        while target == 0:
            target = self.choosePlayer()
            if "Calming Voice" in self.playerEffects[target]:
                print("Player protected by Calming Voice")
                target = 0
        index = chooseHero()
        self.playerHeroes[player].append(self.playerHeroes[target].pop(index))
        self.heroItems[player].append(self.heroItems[target].pop(index))
        self.heroAbilityUsed[player].append(self.heroAbilityUsed[target].pop(index))
        if self.WarriorsAndDruids:
            for i in range(len(self.playerHeroes[target])-1,0,-1):
                if self.heroItems[target][i] == "Cursed Glove":
                    self.playerHeroes[player].append(self.playerHeroes[target].pop(i))
                    self.heroItems[player].append(self.heroItems[target].pop(i))
                    self.heroAbilityUsed[player].append(self.heroAbilityUsed[target].pop(i))

    def tradeHands(self, targetOne: int, targetTwo: int) -> None:
        self.playerHand[targetOne], self.playerHand[targetTwo] = self.playerHand[targetTwo], self.playerHand[targetOne]

    def playModifier(self, player: int, currentRoll: int, isAttacking: bool) -> int:
        boost = 0
        if not self.hasModifier():
            if self.testingPhase: print("You don't have a modifier") #This won't matter because the player won't get the option to pick one
            return 0
        index = int(input("Which Card: "))
        match(Cards[self.playerHand[player][index]]["Effect"]):
            case cardEffect.Modifier:
                boostSign = int(input("+ or - (1 or 0): "))
                if boostSign == 1:
                    boost = Cards[self.playerHand[player][index]]["Positive Effect"]
                else:
                    boost -= Cards[self.playerHand[player][index]]["Negative Effect"]
            case cardEffect.OneModifier:
                if Cards[self.playerHand[player][index]]["Positive Effect"] == 0:
                    boost -= Cards[self.playerHand[player][index]]["Negative Effect"]
                elif Cards[self.playerHand[player][index]]["Negative Effect"] == 0:
                    boost = Cards[self.playerHand[player][index]]["Positive Effect"]
            case cardEffect.Draw2Modifier:
                boostSign = int(input("+ or - (1 or 0): "))
                if boostSign == 1:
                    boost = 1
                else:
                    boost -= 1
                self.drawCard(player,2)
            case cardEffect.Draw1Modifier:
                boostSign = int(input("+ or - (1 or 0): "))
                if boostSign == 1:
                    boost = 2
                else:
                    boost -= 1
                self.drawCard(player)
            case cardEffect.DrawIfAboveModifier:
                boost = 4
                if currentRoll + boost > 11:
                    self.drawCard(player)
            case cardEffect.SearchDiscBelowMod:
                boost -= 4
                if currentRoll + boost < 3:
                    self.drawCard(player)
            case cardEffect.AtkBonusModifier:
                if player == self.activePlayer and isAttacking:
                    positiveBoost = 4
                else:
                    positiveBoost = 2
                boostSign = int(input("+ or - (1 or 0): "))
                if boostSign == 1:
                    boost = positiveBoost
                else:
                    boost -= Cards[self.playerHand[player][index]]["Negative Effect"]
            case cardEffect.DiscardHandModifier:
                self.discardHand(player)
                boost = 7
            case cardEffect.Discard1Modifier:
                if len(self.playerHand[player]) > 0:
                    self.discardSpecific(player)
                    if Cards[self.playerHand[player][index]]["Positive Effect"] == 0:
                        boost -= Cards[self.playerHand[player][index]]["Negative Effect"]
                    elif Cards[self.playerHand[player][index]]["Negative Effect"] == 0:
                        boost = Cards[self.playerHand[player][index]]["Positive Effect"]


        self.discardPile.append(self.playerHand[player].pop(index))
        if self.playerLeaders[player] == "Protecting Horn":
            bonus = int(input())
            match(bonus):
                case 0:
                    boost = 1
                case 1:
                    boost -= 1
        return boost

    def pullCard(self, destination: int, target: int, reqType = cardType.Any, revealHand: bool = False) -> bool:
        #target is who is stolen from, req is true/false for if there is a requirement, reqType is what card type you need to pull or else you dont pull
        index = -1
        if revealHand:
            for i in range(0,len(self.playerHand[target])):
                print(self.playerHand[target][i])
            index = int(input())
        else:
            shuffle(self.playerHand[target])
        pulledCard: str = self.playerHand[target].pop(index)
        if self.testingPhase:
            print(f"Pulled Card: {pulledCard}")
        self.playerHand[destination].append(pulledCard)
        return (Cards[pulledCard]["Card Type"] == reqType) #return if it matched the type you were looking for

    def rollDice(self, player: int, heroIndex: int = -1) -> int:
        diceRoll = randint(1,6) + randint(1,6)
        if player == self.activePlayer:
            diceRoll += self.globalModifier
        diceRoll += "Anuran Cauldron" in self.playerMonsters[player]
        if "Majestelk" in self.playerEffects[player]:
            response = int(input())
            match(response):
                case 0:
                    diceRoll -= 5
                case 1:
                    diceRoll += 5
                case _:
                    diceRoll += 0
        #Items
        #heroIndex is the location of the hero in the party, -1 if not activating a hero ability
        if heroIndex != -1 and self.heroItems[player][heroIndex] != "None":
            equippedItem = self.heroItems[player][heroIndex]
            #Positive Items
            diceRoll += 2*(equippedItem == "Really Big Ring") + 4*(equippedItem == "Even Bigger Ring") 
            #Negative Items
            diceRoll -= 2*(equippedItem == "Curse of the Snake's Eyes") 
            #Card Effects
            diceRoll += 2*("Silver Lining" in self.playerEffects[player])
            if equippedItem == "Biggest Ring Ever":
                count = int(input())
                if count > 3: count = 3
                for i in range(0,count):
                    index = self.selectFromHand(player,canCancel=True)
                    if index == -1:
                        continue
                    else: self.discardPile.append(self.playerHand[player].pop(index))
                    diceRoll += 2
            elif equippedItem == "Mysterious Feather":
                index = self.selectFromHand(player,canCancel=True)
                if index != -1:
                    self.discardPile.append(self.playerHand[player].pop(index))
                    diceRoll += 3
        #Monsters
        diceRoll += "Dark Dragon King" in self.playerMonsters[player]

        #Leaders
        leaderEffect = self.playerLeaders[player]
        if leaderEffect == "Unstable Unicorn":
            leaderEffect = self.playerLeaders[self.unstableUnicornTarget[player]]

        match(leaderEffect):
            case "Charismatic Song":
                diceRoll += 1
            case "Piercing Howl":
                for i in range(0,len(self.heroItems[player])):
                    diceRoll += (self.heroItems[player][i] != "None")
            case "Fearless Flame":
                if askPlayer():
                    self.discardSpecific(self.activePlayer)
                    diceRoll += 1
            
        for i in range(0,self.playerCount):
            if self.playerLeaders[i] == "Noble Shaman" and not self.nobleShamanUsed:
                if askPlayer():
                    diceRoll -= 1
                    self.nobleShamanUsed = True
        if self.testingPhase: print(f"Rolled: {diceRoll}")
        return diceRoll

    def allPlayersDiscard(self, hitSelf: bool = True, type=cardType.Any) -> None:
        for i in range(0,self.playerCount):
            if hitSelf or i != self.activePlayer:
                self.discardSpecific(i,type)

    def draw(self, player: int) -> None: #Spend AP and draw a card as an action
        if "Muscipula Rex" in self.playerMonsters[player] and not self.muscipulaRex:
            self.muscipulaRex = True
        else:
            self.AP -= 1
        self.drawCard(player=player)
        if "Lumbering Demon" in self.playerMonsters[self.activePlayer]:
            if askPlayer():
                self.drawCard(player=player)
                self.discardSpecific(target=player)

    def drawCard(self, player: int, count: int = 1) -> None:
        newCount = 0
        for i in range(0,count):
            if len(mainDeck) == 0:
                self.shuffleGYintoDeck()
            self.playerHand[player].append(mainDeck.pop())
        if verboseMode: print(f"After Draw: {self.playerHand[player]}")

        discardIndex = []
        for i in range(1,count+1):
            if "Rex Major" in self.playerMonsters[player]:
                for i in range(0,count):
                    if Cards[self.playerHand[player][-i]]["Card Type"] == cardType.Modifier:
                        if askPlayer("Draw Again?"):
                            newCount += 1
            elif "Calamity Mongrel" in self.playerMonsters[player]:
                for i in range(count):
                    if Cards[self.playerHand[player][-i]]["Card Type"] == cardType.Challenge:
                        if self.testingPhase or askPlayer(f"Discard card at index {len(self.playerHand[player]) - i} and Draw 2 More?"):
                            newCount += 2
                            discardIndex.append(-i)
                            self.discardPile.append(self.playerHand[player].pop(-i))
            elif Cards[self.playerHand[player][-i]]["Card Type"] == cardType.Magic and "Orthus" in self.playerMonsters[player]:
                if askPlayer():
                    self.playMagic(-i,player)
            elif Cards[self.playerHand[player][-i]]["Card Type"] == cardType.Item and "Malamammoth" in self.playerMonsters[player]:
                if askPlayer():
                    self.playItem(chooseHero(),-i,player)
        if discardIndex:
            discardIndex.sort()
            for i in range(1,len(discardIndex)):
                self.discardPile.append(self.playerHand[player].pop(discardIndex[-i]))
        if verboseMode: print(f"After Discard: {self.playerHand[player]}")
        if newCount > 0:
            self.drawCard(player,newCount)

    def checkAtkRequirements(self,monster) -> bool:
        heroCount, classSet = self.getPartyCounts(self.activePlayer)
        if heroCount < Monsters[monster]["Hero Req"]:
            if self.testingPhase:
                print(f"Not enough Heroes: {heroCount} / {Monsters[monster]["Hero Req"]}")
            return False
        if (Monsters[monster]["Class Req"] != heroClass.NoClass) and not (Monsters[monster]["Class Req"] in classSet):
            if self.testingPhase:
                print(f"No Hero of class {Monsters[monster]["Class Req"]}")
            return False
        return True

    def getPartyCounts(self, target: int) -> tuple[int,set]: #Returns an int value and a list of enum'd ints
        if self.testingPhase:
            print("Getting class counts")
        heroCount = len(self.playerHeroes[target])
        classSet: set = set() #It's a set for no duplicates
        for card in range(0, heroCount):
            if self.testingPhase:
                print(f"Item: {self.heroItems[target][card]}")
            mask = self.heroItems[target][card]
            if Cards[mask]["Effect"] == cardEffect.Mask:
                if mask == "Morph Mask":
                    classSet.add(self.maskClass[target][card])
                else:
                    classSet.add(Cards[self.heroItems[target][card]]["Mask Type"])
            else:
                classSet.add(Cards[self.playerHeroes[target][card]]["Class"])
        classSet.add(self.leaderCurrentType[target])
        classSet.discard(heroClass.NoClass) #Removes noClass from the set because I think there is a card that removes class(?), mainly a safety
        if self.testingPhase:
            print(f"Hero Count: {heroCount}")
            print(f"Classes in Party: {classSet}")
        if len(classSet) >= self.winCountReq:
            self.endGame()#"Classes", target)
        return heroCount, classSet

    def discardHand(self, player: int) -> None:
        if not self.playerHand[self.activePlayer]: return #Return if empty
        handSize = len(self.playerHand[player])
        for card in range(0,handSize):
            self.discardPile.append(self.playerHand[player].pop())
        for i in range(0,self.playerCount):
            if "Razor Tongue" in self.playerMonsters[i]:
                self.drawCard(player=i)

    def discardDraw(self) -> None: #Pay 3 AP, discard your hand, draw 5
        if self.AP > 2:
            self.AP -= 3
        else:
            print("Not enough AP")
            return
        self.discardHand(self.activePlayer)
        self.drawCard(self.activePlayer,5)

    def discardSpecific(self, target, type=cardType.Any, count=1, canCancel: bool = False) -> int:
        if not self.playerHand[target]: return 0
        if len(self.playerHand[target]) < count: count = len(self.playerHand[target])
        for i in range(0,count):
            cardIndex = self.selectFromHand(target,type,canCancel)
            if cardIndex == -1:
                count = i
                continue
            self.discardPile.append(self.playerHand[target].pop(cardIndex))
        for i in range(0,self.playerCount):
            if "Razor Tongue" in self.playerMonsters[i] and i != target:
                self.drawCard(i)
        return count

    def updateDecks(self) -> int:
        #Configs add cards to the deck in use
        #Sets how many classes you need to win based on the expansions in use
        req = 6
        #Adds the cards from each expansion to the main deck and monster deck
        if self.WarriorsAndDruids:
            monsterDeck.extend(wadMonsterDeck)
            mainDeck.extend(wadDeck)
            req = 7
        if self.BerserkersAndNecromancers:
            monsterDeck.extend(banMonsterDeck)
            mainDeck.extend(banDeck)
            req = 7
        if self.DragonSorcerers:
            monsterDeck.extend(dsMonsterDeck)
            mainDeck.extend(dsDeck)
        if self.MonsterExpansion:
            monsterDeck.extend(moeDeck)
        if self.HereToSleigh:
            mainDeck.extend(htsDeck)
        if self.BannerQuest:
            monsterDeck.extend(baqMonsterDeck)
            mainDeck.extend(baqDeck)

        # if self.ranked:
        #     #Remove all banned monsters from the monster deck
        #     for i in range(0,len(rankedMonsterBanlist)):
        #         if rankedMonsterBanlist[i] in monsterDeck:
        #             monsterDeck.remove(rankedMonsterBanlist[i])
        return req

    def selectFromHand(self, target, type=cardType.Any, canCancel: bool = False) -> int:
        #Stops the player from being able to discard if they cannot discard the specific type of card they need to activate the effect
        hasCard = False
        if not type == cardType.Any:
            for i in range(0,len(self.playerHand[target])):
                if Cards[self.playerHand[target][i]]["Card Type"] == type:
                    hasCard = True
                    break
            if not hasCard: return -1
        index, cancelled = chooseHand(canCancel)
        if cancelled and canCancel:
            return -1
        if type != Cards[self.playerHand[target][index]]["Card Type"] and not type == cardType.Any:
            self.selectFromHand(target,type,canCancel)
        return index

    def chooseLeader(self, playerCount) -> None: #Pick your leader at the start of the game. Only used in casual
        if self.testingPhase:
            print("Leader Section:\n")
        for i in range(1, playerCount+1):
            self.leaderCurrentType[i] = Leaders[(self.playerLeaders[i])]["Class"]
            if self.testingPhase:
                print(f"Player {i}: {self.playerLeaders[i]}, Class: {self.leaderCurrentType[i]}")

    #For the KSE/IE leaders, asks player if they want to switch types, then switches if they say yes
    def leaderTypeSwitch(self, activePlayer: int, playerCount) -> None:
        leader=self.playerLeaders[activePlayer]
        if input(f"{switchLeaderType}\n") == "y":
            leaderType = self.leaderCurrentType[activePlayer]
            match leader:
                case "Brutal Bow":
                    #Fighter/Ranger
                    if leaderType == heroClass.Fighter:
                        self.leaderCurrentType[activePlayer] = heroClass.Ranger
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Fighter
                case "Mystical Maestro":
                    #Wizard/Bard
                    if leaderType == heroClass.Wizard:
                        self.leaderCurrentType[activePlayer] = heroClass.Bard
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Wizard
                case "Veiled Raider":
                    #Guardian/Thief
                    if leaderType == heroClass.Guardian:
                        self.leaderCurrentType[activePlayer] = heroClass.Thief
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Guardian
                case "Unstable Unicorn":
                    #Copy another Leader
                    if playerCount == 2:
                        if activePlayer == 1:
                            self.unstableUnicornTarget[activePlayer] = 2
                        else:
                            self.unstableUnicornTarget[activePlayer] = 1
                    else:
                        self.unstableUnicornTarget[activePlayer] = self.choosePlayer()
                case "Fierce Panguardian":
                    #Guardian/Fighter
                    if leaderType == heroClass.Guardian:
                        self.leaderCurrentType[activePlayer] = heroClass.Fighter
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Guardian
                case "Illusive Trickster":
                    #Wizard/Thief
                    if leaderType == heroClass.Wizard:
                        self.leaderCurrentType[activePlayer] = heroClass.Thief
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Wizard
                case "Rhythmic Archer":
                    #Bard/Ranger
                    if leaderType == heroClass.Bard:
                        self.leaderCurrentType[activePlayer] = heroClass.Ranger
                    else:
                        self.leaderCurrentType[activePlayer] = heroClass.Bard

    def choosePlayer(self, req: str = "None") -> int:
        if self.playerCount == 2: 
            if self.activePlayer == 1:
                otherPlayer = 2
            else:
                otherPlayer = 1
        else:
            otherPlayer = int(input())
        match(req):
            case "hasCard": #has card in hand
                player = int(input())
                if not self.playerHand[self.activePlayer] or (not self.playerHand[otherPlayer] and self.playerCount == 2):
                    self.choosePlayer(req = "hasCard")   
            case "hasHero":
                player = int(input())
                if not self.playerHeroes[self.activePlayer] or (not self.playerHeroes[otherPlayer] and self.playerCount == 2):
                    self.choosePlayer(req = "hasHero")
            case "None": #Non-specific, no requirements
                return otherPlayer
        return player
    
    def checkHand(self, type, player: int) -> bool:
        for card in range(0,len(self.playerHand[player])):
            if Cards[self.playerHand[player][card]]["Card Type"] == type:
                return True
        return False
    
    def hasModifier(self) -> list[int]:
        hasChallenge: list[int] = []
        stagguardPlayer = -1
        for i in range(0,self.playerCount):
            if "Stagguard" in self.playerEffects[i]:
                stagguardPlayer: int = i
        for j in range(0,self.playerCount):
            if not(stagguardPlayer == -1 or j == stagguardPlayer):
                continue
            for k in range(0,len(self.playerHand[j])):
                if Cards[self.playerHand[j][k]]["Card Type"] == cardType.Modifier:
                    hasChallenge.append(j)
        return hasChallenge

    def hasCardEffect(self, effect,player) -> bool:
        for i in range(0,len(self.playerHand[player])):
            if Cards[self.playerHand[player][i]]["Effect"] == effect:
                return True
        return False
    
    def excavate(self, player, count, type=cardType.Any) -> None:
        matches: int = 0
        for i in range(-1,-count-1,-1):
            print(mainDeck[i])
            if Cards[mainDeck[i]]["Card Type"] == type:
                matches += 1
        if type == cardType.Any or matches > 1: #Multiple selectable cards
            choice = int(input())
            self.playerHand[player].append(mainDeck.pop(choice))
        elif matches == 0: return #No cards of the right type
        else: #One card of the right type
            index = 0
            for i in range(-1,-count-1,-1):
                if Cards[mainDeck[i]]["Card Type"] == type:
                    index = i
            self.playerHand[player].append(mainDeck[index])

    def shuffleGYintoDeck(self) -> None:
        mainDeck.extend(self.discardPile)
        self.discardPile.clear()
        shuffle(mainDeck)

    def revealCard(self, index: int, player: int) -> None:
        print(self.playerHand[player][index])
        return
    
    def manualControl(self, playerCount: int) -> None:
        for i in range(0,playerCount):
            if not askPlayer("Enter manual control mode?"):
                return
        self.manualControlMode = True
        return
    
#Stores the x and y values of a button, as when a button is hidden it loses said values
class position:
    x = 0
    y = 0
    def __init__(self, x, y):
        self.x = x
        self.y = y



if __name__ == '__main__':
    localGame = game(2)
    localGame.startGame()