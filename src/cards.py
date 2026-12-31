from enum import Enum
from config import *
#from card_images import *
from ranked_banlist import *

class rollEffect(Enum):
    saffyrePhoenix = 0
    
#The type of the card - helps with determining where to put in after use
class cardType(Enum):
    NoCard    = 0
    Modifier  = 1
    Magic     = 2
    Item      = 3
    Hero      = 4
    Leader    = 5
    Monster   = 6
    Any       = 7
    Challenge = 8 #Monster Expansion only
    Gift      = 9 #Here to Sleigh only
    #Banner    = 10#Banner Quest Only

#The class of the Hero - used for attacking monsters, winning the game off of having 5 different types,
#and some other card specific interactions
class heroClass(Enum):
    NoClass     = 0
    Thief       = 1
    Guardian    = 2
    Ranger      = 3
    Fighter     = 4
    Bard        = 5
    Wizard      = 6
    Berserker   = 7
    Necromancer = 8
    Warrior     = 9
    Druid       = 10
    Sorcerer    = 11
    #12 is used for the Hunter Banner

#The switch/case for what happens when you win or lose the roll to attack
class monsterRollEffect(Enum):
    noEffect     = 0
    slay         = 1
    discard      = 2
    sacrifice    = 3
    discardHand  = 4 #BaN Expansion
    sacrificeTwo = 5 #BaN Expansion
    discardTwo   = 6 #DSE

#Monster Expansion attack requirements - since Monster Expansion has extra requirements to attack
#some of the monsters, a separate enum was included for it
class MoExAtkReq(Enum):
    noReq           = 0
    discard         = 1
    discardTwo      = 2
    discardSpecific = 3
    heroClass       = 4

#Used for switch/case and basically all of the effects related to banners 
class bannerType(Enum):
    Bard = 0
    Berserker = 1
    Druid = 2
    Fighter = 3
    Guardian = 4
    Hunter = 5
    Necromancer = 6
    Ranger = 7
    Thief = 8
    Warrior = 9
    Wizard = 10

#The effect of Items/Spells/Monsters when played/used
class cardEffect(Enum):
    NoEffect = 0
    #Action
    Challenge = 1
    Modifier = 2
    #Item
        #Base Game
    BardMask              = 3
    DecoyDoll             = 4
    Mask                  = 5
    ParticularlyRustyCoin = 6
    ReallyBigRing         = 7
        #Warriors and Druids
    BottomlessBag         = 8
    EvenBiggerRing        = 9
    TemporalHourglass     = 10
        #Berserkers and Necromancers
    BiggestRingEver       = 11
    GobletOfCaffeination  = 12
    SilverLining          = 13
        #Dragon Sorcerers
        #KSE
    MysteriousFeather     = 14
    #Cursed Items
    CurseOfTheSnakesEyes  = 15
    SealingKey            = 16
    SuspiciouslyShinyCoin = 17
        #Warriors and Druids
    CursedGlove           = 18
    SoulTether            = 19
        #Berserkers and Necromancers
    DragonsBile           = 20
    SoulboundGrimoire     = 21
    #Magic
        #Base Game
    CallToTheFallen       = 22
    CriticalBoost         = 23
    DestructiveSpell      = 24
    EnchantedSpell        = 25
    EntanglingTrap        = 26
    ForcedExchange        = 27
    ForcefulWinds         = 28
    WindsOfChange         = 30
        #Warriors and Druids
    BeastCall             = 31
    RapidRefresh          = 32
        #Berserkers and Necromancers
    LightningLabrys       = 33
    MassSacrifice         = 34
        #Dragon Sorcerers
    EggOfFortune          = 35
        #KSE
    CaptivatingSpell      = 36   
    #Other Action Cards
    ClassChallenge        = 37
    Draw2Modifier         = 38
    Draw1Modifier         = 39
    DrawIfAboveModifier   = 40
    SearchDiscBelowMod    = 41
    AtkBonusModifier      = 42
    DiscardHandModifier   = 43
    Discard1Modifier      = 44
    RuleCard              = 45
    #Heroes
    BadAxe          = 46
    BearyWise       = 47
    HeavyBear       = 48
    PanChucks       = 49
    QiBear          = 50
    ToughTeddy      = 51
    DodgyDealer     = 52
    FuzzyCheeks     = 53
    GreedyCheeks    = 54
    LuckyBucky      = 55
    MellowDee       = 56
    TipsyTootie     = 57
    CalmingVoice    = 58
    HolyCurselifter = 59
    IronResolve     = 60
    MightyBlade     = 61
    VibrantGlow     = 62
    WiseShield      = 63
    Bullseye        = 64
    Hook            = 66
    QuickDraw       = 67
    SeriousGrey     = 68
    SharpFox        = 69
    Wildshot        = 70
    WilyRed         = 71
    Meowzio         = 72
    PlunderingPuma  = 73
    Shurikitty      = 74
    SilentShadow    = 75
    SlipperyPaws    = 76
    SmoothMimimeow  = 77
    BunBun          = 78
    Fluffy          = 79
    Hopper          = 80
    Snowball        = 81
    Spooky          = 82
    Whiskers        = 83
    Wiggles         = 84
    #Warriors and Druids
    BigBuckley      = 85
    BuckOmens       = 86
    DoeFallow       = 87
    Majestelk       = 88
    MagusMoose      = 89
    Maegisty        = 90
    Stagguard       = 91
    BlindingBlade   = 92
    CriticalFang    = 93
    HardenedHunter  = 94
    LootingLupo     = 95
    SilentShield    = 96
    TenaciousTimber = 97
    WolfgangPack    = 98
    #Berserkers and Necromancers
    Annihilator        = 99
    BrawlingSpirit     = 100
    GruesomeGladiator  = 101
    Meowntain          = 102
    RabidBeast         = 103
    RoaryalGuard       = 104
    ViciousWildcat     = 105
    UnbridledFury      = 106
    BarkHexer          = 107
    BeholdenRetriever  = 108
    BoneCollector      = 109
    BostonTerror       = 110
    GrimPupper         = 111
    HollowHusk         = 112
    PerfectVessel      = 113
    ShadowSaint        = 114
    #Dragon Sorcerers
    Dystortivern       = 115
    Extraga            = 116
    Dragalter          = 117
    Luut               = 118
    Renovern           = 119
    Mirroryu           = 120
    Smok               = 121
    Oracon             = 122
    Shamanaga          = 123
    #KSE
    Bearserker         = 124
    Hamlet             = 125
    ComplexIllusion    = 126
    Enchantler         = 127
    Hoodwink           = 128
    PurringBandit      = 129
    NimbleGray         = 130
    Mimi               = 131

    PullCard           = 132
    ForceDiscard       = 133
    Draw2              = 134
    SearchDiscard      = 135
    StealHero          = 136
    PullAndPlay        = 137
    Play2              = 138
    OneModifier        = 139 #One Modifier is for the modifiers that are only + or - and not both. Forces you into its only modifier

    GiftBearer         = 140
    SantaClaws         = 141
    ChristmasCarol     = 142
    LilDrummerBard     = 143
    ShinyNose          = 144
    SnowSlinger        = 145
    Prancer            = 146
    ShootingStar       = 147
    FireplaceFugitive  = 148
    GiftBagBandit      = 149
    Evergreen          = 150
    HollyJolly         = 151

    FreshlySharpenedSkates = 152
    MilkAndCookies         = 153
    Gift                   = 29 #29 is unused, but I'm not fixing the list. Also, rewriting this was convenient. sorry
    #Gifts
    BagOfHoldingGifts    = 154
    EZMixPotions         = 155
    MythicalMystery      = 156
    RudolphsNose         = 157
    SnowsofTime          = 158
    TheGiftofDestruction = 159
    WarmSocks            = 160
    EndlessUnwrapping    = 161
    GagGift              = 162
    LumpofCoal           = 163
    MintConditionMittens = 164
    PotluckSurprise      = 165
    ReallyItchySweater   = 166
    WatchfulMedallion    = 167
    WhiteElephant        = 168 
    relicAmp             = 169
    synergyBoost         = 170
    boneBruiser          = 171
    crushingCrusader     = 172
    deftPaw              = 173
    graveHowl            = 174
    loopyLyricist        = 175
    mysticalMelody       = 176
    shadowStriker        = 177
    thornBlade           = 178
    ursineProtector      = 179
    wildHooves           = 180

    howlOfTheDead        = 181
    reigningKing         = 182
     
#The effect of the monsters on your field
# class monsterEffect(Enum):
#     noEffect            = 0
#     abyssQueen          = 1
#     anuranCauldron      = 2
#     arcticAries         = 3
#     bloodwing           = 4
#     corruptedSabretooth = 5
#     crownedSerpent      = 6
#     darkDragonKing      = 7
#     dracos              = 8
#     malamammoth         = 9
#     megaSlime           = 10
#     orthus              = 11
#     rexMajor            = 12
#     terratuga           = 13
#     titanWyvern         = 14
#     warwornOwlbear      = 15
#     #WaD
#     feralDragon         = 16
#     muscipulaRex        = 17
#     #BaN
#     doombringer         = 18
#     reptilianRipper     = 19
#     #MoEx
#     ancientMegashark    = 20
#     clawedNightmare     = 21
#     dragonWasp          = 22
#     goretelodont        = 23
#     lumberingDemon      = 24
#     possessedPlush      = 25
#     reefRipper          = 26
#     saffyrePhoenix      = 27
#     scavengerGriffin    = 28
#     venomousGemini      = 29
#     voltclawLion        = 30
#     wanderingBehemoth   = 31
#     wickedSeaSerpent    = 32
#     #BanQ
#     chitinScourge       = 33
#     razorTongue         = 34

    
#Party Leaders

Leaders = {
    "None" : {
        "Image" : '', #The directory for the image
        "Class" : 0, #The type of the Leader
        "Secondary Class" : 0, #The type is switches to if it can
        "Effect" : 0, #The effect when activated
        "Activatable" : 0, #If you can activate its effect by clicking on it
        "Start of Turn" : 0, #If it can change its Class at the start of the turn (or is the Unicorn)
        "Description" : "", #The leader's effect
        },
    "Charismatic Song" : {
        "Image" : 'src/card_images/BaseGame/Leaders/charismaticSong.png',
        "Class" : heroClass.Bard,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you roll to use a Hero card's effect, +1 to your roll."
    },
    "Fist of Reason" : {
        "Image" : 'src/card_images/BaseGame/Leaders/fistOfReason.png',
        "Class" : heroClass.Fighter,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you roll to CHALLENGE, +2 to your roll."
    },
    "Shadow Claw" : {
        "Image" : 'src/card_images/BaseGame/Leaders/shadowClaw.png',
        "Class" : heroClass.Thief,
        "Activatable" : True,
        "Start of Turn" : False,
        "AP Cost" : 1,
        "Description" : "Once per turn on your turn, you may spend an action point to pull a card from another player's hand."
    },
    "Cloaked Sage" : {
        "Image" : 'src/card_images/BaseGame/Leaders/cloakedSage.png',
        "Class" : heroClass.Wizard,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you play a Magic card, DRAW a card."
    },
    "Divine Arrow" : {
        "Image" : 'src/card_images/BaseGame/Leaders/divineArrow.png',
        "Class" : heroClass.Ranger,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you roll to ATTACK a Monster card, +1 to your roll."
    },
    "Protecting Horn" : {
        "Image" : 'src/card_images/BaseGame/Leaders/protectingHorn.png',
        "Class" : heroClass.Guardian,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you play a Modifier card on a roll, +1 or -1 to that roll."
    },
    "Noble Shaman" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Leaders/nobleShaman.png',
        "Class" : heroClass.Druid,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Once per turn on each player's turn, you may choose any player's roll. -1 to that roll."
    },
    "Piercing Howl" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Leaders/piercingHowl.png',
        "Class" : heroClass.Warrior,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you roll, +1 to your roll for each Item card equipped to a Hero card in your party."
    },
    "Gnawing Dread" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Leaders/gnawingDread.png',
        "Class" : heroClass.Necromancer,
        "Activatable" : True,
        "Start of Turn" : False,
        "AP Cost" : 2,
        "Description" : "Once per turn on your turn, you may spend 2 action points to search the discard pile for a card and add it to your hand."
    },
    "Raging Manticore" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Leaders/ragingManticore.png',
        "Class" : heroClass.Berserker,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you SLAY a Monster card, DRAW 2 cards."
    },
    "Fearless Flame" : {
        "Image" : 'src/card_images/DragonSorcerers/Leaders/fearlessFlame.png',
        "Class" : heroClass.Sorcerer,
        "Activatable" : False,
        "Start of Turn" : False,
        "Description" : "Each time you roll the dice, you may DISCARD a card. If you do, +1 to your roll."
    },
    "Brutal Bow" : {
        "Image" : 'src/card_images/KSE/Leaders/brutalBow.png',
        "Class" : heroClass.Fighter,
        "Secondary Class" : heroClass.Ranger,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "At the beginning of your turn, you may switch The Brutal Bow's class between Fighter and Ranger. Each time you DESTROY a Hero card, DRAW a card."
    },
    "Mystical Maestro" : {
        "Image" : 'src/card_images/KSE/Leaders/mysticalMaestro.png',
        "Class" : heroClass.Wizard,
        "Secondary Class" : heroClass.Bard,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "At the beginning of your turn, you may switch The Mystical Maestro's class between Mage and Bard. Each time you roll 4 or less (including Modifier cards), you may DRAW a card."
    },
    "Veiled Raider" : {
        "Image" : 'src/card_images/KSE/Leaders/veiledRaider.png',
        "Class" : heroClass.Guardian,
        "Secondary Class" : heroClass.Thief,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "At the beginning of your turn, you may switch The Veiled Raider's class between Guardian and Thief. Each time you roll 12 or more (including Modifier cards), you may STEAL a Hero."
    },
    "Unstable Unicorn" : {
        "Image" : 'src/card_images/KSE/Leaders/unstableUnicorn.png',
        "Class" : heroClass.NoClass,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "The Unstable Unicorn has no class. At the beginning of your turn, you may choose another player's Party Leader card. The Unstable Unicorn's skill is that Party Leader card's skill until your next turn."
    },
    "Fierce Panguardian" : {
        "Image" : 'src/card_images/KSE/IndividualExclusives/fiercePanguardian.png',
        "Class" : heroClass.Fighter,
        "Secondary Class" : heroClass.Guardian,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "At the beginning of your turn, you may switch The Fierce Panguardian's class between Guardian and Fighter. Each time you CHALLENGE another player's card, that player cannot play Modifier cards until the end of the turn."
    },
    "Illusive Trickster" : {
        "Image" : 'src/card_images/KSE/IndividualExclusives/illusiveTrickster.png',
        "Class" : heroClass.Thief,
        "Secondary Class" : heroClass.Wizard,
        "Activatable" : True,
        "Start of Turn" : True,
        "AP Cost" : 0,
        "Description" : "At the beginning of your turn, you may switch The Illusive Trickster's class between Wizard and Thief. Once per turn on your turn, you may DISCARD a Magic card, then DRAW 3 cards."
    },
    "Rhythmic Archer" : {
        "Image" : 'src/card_images/KSE/IndividualExclusives/rhythmicArcher.png',
        "Class" : heroClass.Ranger,
        "Secondary Class" : heroClass.Bard,
        "Activatable" : False,
        "Start of Turn" : True,
        "Description" : "At the beginning of your turn, you may switch The Rhythmic Archer's class between Bard and Ranger. Each time any player (including you) unsuccessfully rolls to ATTACK a Monster card, you may DRAW a card."
    }
}
#Monsters
Monsters = {
    "None" : {
        "Image": '', #Directory to the image
        "Hero Req"    : 0, #Number of Heroes required to attack the monster
        "Class Req"   : heroClass.NoClass, #Type of Hero required to attack the monster
        "Lose Roll"   : 1, #The number you need to roll or below to get the Lose effect
        "Lose Effect" : monsterRollEffect.slay, #What happens when you roll or below the Lose roll
        "Win Roll"    : 1, #The number you need to roll or above to get the Win effect
        "Win Effect"  : monsterRollEffect.slay, #What happens when you roll or above the Win roll
        #"Effect"      : monsterEffect.noEffect, #The monster's effect - Probably will change a lot of them to
                                                #noEffect because it will use the names instead
        "Description" : "None" #Its effect written on the card
    },
    "Abyss Queen" : {
        "Image" : 'src/card_images/BaseGame/Monsters/abyssQueen.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 5,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.abyssQueen,
        "Description" : "Each time another player plays a Modifier card on one of your rolls, +1 to your roll."
    },
    "Anuran Cauldron" : {
        "Image" : 'src/card_images/BaseGame/Monsters/anuranCauldron.png',
        "Hero Req"    : 3,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.anuranCauldron,
        "Description" : "Each time you roll, +1 to your roll."
    },
    "Arctic Aries" : {
        "Image" : 'src/card_images/BaseGame/Monsters/arcticAries.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 10,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.arcticAries,
        "Description" : "Each time you successfully roll to use a Hero card's effect, you may DRAW a card."
    },
    "Bloodwing" : {
        "Image" : 'src/card_images/BaseGame/Monsters/bloodwing.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.bloodwing,
        "Description" : "Each time another player CHALLENGES you, that player must DISCARD a card."
    },
    "Corrupted Sabretooth" : {
        "Image" : 'src/card_images/BaseGame/Monsters/corruptedSabretooth.png',
        "Hero Req"    : 3,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.corruptedSabretooth,
        "Description" : "Each time you would DESTROY a Hero card, you may STEAL that Hero card instead."
    },
    "Crowned Serpent" : {
        "Image" : 'src/card_images/BaseGame/Monsters/crownedSerpent.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 7,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 10,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.crownedSerpent,
        "Description" : "Each time any player (including you) plays a Modifier card, you may DRAW a card."
    },
    "Dark Dragon King" : {
        "Image" : 'src/card_images/BaseGame/Monsters/darkDragonKing.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Bard,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.darkDragonKing,
        "Description" : "Each time you roll for a Hero card's effect, +1 to your roll."
    },
    "Dracos" : {
        "Image" : 'src/card_images/BaseGame/Monsters/dracos.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 5,
        "Lose Effect" : monsterRollEffect.slay,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.sacrifice,
        #"Effect"      : monsterEffect.dracos,
        "Description" : "Each time a Hero card in your Party is destroyed, you may DRAW a card."
    },
    "Malamammoth" : {
        "Image" : 'src/card_images/BaseGame/Monsters/malamammoth.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Ranger,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.malamammoth,
        "Description" : "Each time you DRAW an Item card, you may play it immediately."
    },
    "Mega Slime" : {
        "Image" : 'src/card_images/BaseGame/Monsters/megaSlime.png',
        "Hero Req"    : 4,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 7,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.megaSlime,
        "Description" : "You may spend an extra action point on each of your turns."
    },
    "Orthus" : {
        "Image" : 'src/card_images/BaseGame/Monsters/orthus.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Wizard,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.orthus,
        "Description" : "Each time you DRAW a Magic card, you may play it immediately."
    },
    "Rex Major" : {
        "Image" : 'src/card_images/BaseGame/Monsters/rexMajor.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Guardian,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.rexMajor,
        "Description" : "Each time you DRAW a Modifier card, you may reveal it and DRAW a second card."
    },
    "Terratuga" : {
        "Image" : 'src/card_images/BaseGame/Monsters/terratuga.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 7,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 11,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.terratuga,
        "Description" : "Your Hero cards cannot be destroyed."
    },
    "Titan Wyvern" : {
        "Image" : 'src/card_images/BaseGame/Monsters/titanWyvern.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Fighter,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.titanWyvern,
        "Description" : "Each time you roll for a Challenge card, +1 to your roll."
    },
    "Warworn Owlbear" : {
        "Image" : 'src/card_images/BaseGame/Monsters/warwornOwlbear.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Thief,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.warwornOwlbear,
        "Description" : "Item cards you play cannot be challenged."
    },
    #Warriors and Druids Monsters
    "Feral Dragon" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Monsters/feralDragon.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.feralDragon,
        "Description" : "Each time any player sacrifices a card, DRAW a card."
    },
    "Muscipula Rex" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Monsters/muscipulaRex.png',
        "Hero Req"    : 3,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 7,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 10,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.muscipulaRex,
        "Description" : "Once per turn on your turn, you may DRAW a card without spending an action point."
    },
    #Berserkers and Necromancers Monsters
    "Doombringer" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Monsters/doombringer.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Necromancer,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discardHand,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.doombringer,
        "Description" : "Each time you SACRIFICE a card, you may choose a card from the discard pile, add it to your hand."
    },
    "Reptilian Ripper" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Monsters/reptilianRipper.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Berserker,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrificeTwo,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.reptilianRipper,
        "Description" : "Each time you roll to ATTACK a Monster card, +2 to your roll."
    },
    "Ancient Megashark" : {
        "Image" : 'src/card_images/MonsterExpansion/ancientMegashark.png',
        "Hero Req"    : 1,
        "MoEx AtkReq" : MoExAtkReq.discard,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.ancientMegashark,
        "Description" : "Each time you roll to ATTACK a Monster card, +1 to that roll."
    },
    "Clawed Nightmare" : {
        "Image" : 'src/card_images/MonsterExpansion/clawedNightmare.png',
        "Hero Req"    : 3,
        "MoEx AtkReq" : MoExAtkReq.heroClass,
        "Class Req"   : heroClass.Bard,
        "Class Req 2" : heroClass.Thief,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.clawedNightmare,
        "Description" : "Each time you end your turn with no cards in your hands, you may pull 2 cards from another player's hand."
    },
    "Dragon Wasp" : {
        "Image" : 'src/card_images/MonsterExpansion/dragonWasp.png',
        "Hero Req"    : 1,
        "MoEx AtkReq" : MoExAtkReq.discardTwo,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.dragonWasp,
        "Description" : "Each time one of your Hero cards would be sacrificed or destroyed, you may DISCARD 2 cards instead."
    },
    "Goretelodont" : {
        "Image" : 'src/card_images/MonsterExpansion/goretelodont.png',
        "Hero Req"    : 3,
        "MoEx AtkReq" : MoExAtkReq.heroClass,
        "Class Req"   : heroClass.Guardian,
        "Class Req 2" : heroClass.Ranger,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.goretelodont,
        "Description" : "Each time you end your turn with no cards in your hand, you may DRAW 3 cards."
    },
    "Lumbering Demon" : {
        "Image" : 'src/card_images/MonsterExpansion/lumberingDemon.png',
        "Hero Req"    : 2,
        "MoEx AtkReq" : MoExAtkReq.noReq,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 5,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.lumberingDemon,
        "Description" : "Each time you would DRAW a card, you may DRAW 2 cards and DISCARD a card instead."
    },
    "Possessed Plush" : {
        "Image" : 'src/card_images/MonsterExpansion/possessedPlush.png',
        "Hero Req"    : 1,
        "MoEx AtkReq" : MoExAtkReq.discardSpecific,
        "Spec Discard": cardType.Challenge,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.possessedPlush,
        "Description" : "Each time you play a Challenge card, DRAW a card."
    },
    "Reef Ripper" : {
        "Image" : 'src/card_images/MonsterExpansion/reefRipper.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.slay,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.sacrifice,
        #"Effect"      : monsterEffect.reefRipper,
        "Description" : "Each time you unsuccessfully roll to use a Hero card's effect, you may DRAW a card."
    },
    "Saffyre Phoenix" : {
        "Image" : 'src/card_images/MonsterExpansion/saffyrePhoenix.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 8,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 13,
        "Win Effect"  : monsterRollEffect.slay,
        "Roll Effect" : rollEffect.saffyrePhoenix,
        #"Effect"      : monsterEffect.saffyrePhoenix, #Remember to add the +2 per Hero bonus
        "Description" : "Each time one of your Hero cards is sacrificed or destroyed, you may play a Hero card from your hand immediately."
    },
    "Scavenger Griffin" : {
        "Image" : 'src/card_images/MonsterExpansion/scavengerGriffin.png',
        "Hero Req"    : 3,
        "MoEx AtkReq" : MoExAtkReq.heroClass,
        "Class Req"   : heroClass.Fighter,
        "Class Req 2" : heroClass.Wizard,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.scavengerGriffin,
        "Description" : "Each time you end your turn with no cards in your hand, you may STEAL a Hero card."
    },
    "Venomous Gemini" : {
        "Image" : 'src/card_images/MonsterExpansion/venomousGemini.png',
        "Hero Req"    : 5,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.venomousGemini,
        "Description" : "Venomous Gemini counts for 2 Monsters."
    },
    "Voltclaw Lion" : {
        "Image" : 'src/card_images/MonsterExpansion/voltclawLion.png',
        "Hero Req"    : 1,
        "MoEx AtkReq" : MoExAtkReq.discardSpecific,
        "Spec Discard": cardType.Magic,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.voltclawLion,
        "Description" : "Each time you play a Magic card, DRAW a card."
    },
    "Wandering Behemoth" : {
        "Image" : 'src/card_images/MonsterExpansion/wanderingBehemoth.png',
        "Hero Req"    : 1,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 10,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.wanderingBehemoth, #remember to add the +1 per Hero bonus
        "Description" : "Each time one of your Hero cards is sacrificed or destroyed, you may DRAW a card."
    },
    "Wicked Sea Serpent" : {
        "Image" : 'src/card_images/MonsterExpansion/wickedSeaSerpent.png',
        "Hero Req"    : 1,
        "MoEx AtkReq" : MoExAtkReq.discardSpecific,
        "Spec Discard": cardType.Item,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 7,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.wickedSeaSerpent,
        "Description" : "Each time you play an Item card, DRAW a card."
    },
    #Banner Quest Monsters
    "Chitin Scourge" : {
        "Image" : 'src/card_images/BannerQuest/Monsters/chitinScourge.png',
        "Hero Req"    : 3,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 6,
        "Lose Effect" : monsterRollEffect.sacrifice,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.chitinScourge,
        "Description" : "Each time another player rolls to ATTACK a Monster card, -1 to that roll."
    },
    "Razor Tongue" : {
        "Image" : 'src/card_images/BannerQuest/Monsters/razorTongue.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.NoClass,
        "Lose Roll"   : 5,
        "Lose Effect" : monsterRollEffect.discard,
        "Win Roll"    : 9,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.razorTongue,
        "Description" : "Each time another player discards any number of cards, DRAW a card."
    },
    #Dragon Sorcerers Monsters
    "Calamity Mongrel" : {
        "Image" : 'src/card_images/DragonSorcerers/Monsters/calamityMongrel.png',
        "Hero Req"    : 2,
        "Class Req"   : heroClass.Sorcerer,
        "Lose Roll"   : 4,
        "Lose Effect" : monsterRollEffect.discardTwo,
        "Win Roll"    : 8,
        "Win Effect"  : monsterRollEffect.slay,
        #"Effect"      : monsterEffect.razorTongue,
        "Description" : "Each time you DRAW a Challenge card, you may DISCARD it and DRAW 2 cards."
    }
}
Cards = {
    "None" : {
        "Effect" : cardEffect.NoEffect,
        "Description" : "For testing purposes"
    },
    #Action
    "Challenge" : {
        "Image" : 'src/card_images/BaseGame/Cards/challenge.png',
        "Effect" : cardEffect.Challenge,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card."
    },
    "Fighter Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/fighterChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Fighter,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Bard Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/bardChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Bard,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Guardian Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/guardianChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Guardian,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Ranger Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/rangerChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Ranger,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Thief Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/thiefChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Thief,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Wizard Challenge" : {
        "Image" : 'src/card_images/KSE/Cards/wizardChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Wizard,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Druid Challenge" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/druidChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Druid,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Warrior Challenge" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/warriorChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Warrior,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Berserker Challenge" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/berserkerChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Berserker,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Necromancer Challenge" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/necromancerChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Necromancer,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Sorcerer Challenge" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/sorcererChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Requirement" : heroClass.Sorcerer,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "Garbage Gift Challenge" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/GarbageGiftChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +1 to your roll for each Garbage Gift card in your Stockpile."
    },
    "Good Gift Challenge" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/GoodGiftChallenge.png',
        "Effect" : cardEffect.Challenge,
        "Card Type" : cardType.Challenge,
        "Description" : "You may play this card when another player attempts to play a Hero, Item, or Magic card. CHALLENGE that card. +3 to your roll"
    },
    "+4 Modifier" : {
        "Image" : 'src/card_images/BaseGame/Cards/+4-0BaseModifier.png',
        "Effect" : cardEffect.OneModifier,
        "Positive Effect" : 4,
        "Negative Effect" : 0,
        "Quantity" : 4,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +4 to that roll."
    },
    "+3/-1 Modifier" : {
        "Image" : 'src/card_images/BaseGame/Cards/+3-1BaseModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 3,
        "Negative Effect" : 1,
        "Quantity" : 4,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +3 or -1 to that roll."
    },
    "+2/-2 Modifier" : {
        "Image" : 'src/card_images/BaseGame/Cards/+2-2BaseModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 2,
        "Negative Effect" : 2,
        "Quantity" : 9,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +2 or -2 to that roll."
    },
    "+1/-3 Modifier" : {
        "Image" : 'src/card_images/BaseGame/Cards/+1-3BaseModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 3,
        "Quantity" : 4,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -3 to that roll."
    },
    "-4 Modifier" : {
        "Image" : 'src/card_images/BaseGame/Cards/+0-4BaseModifier.png',
        "Effect" : cardEffect.OneModifier,
        "Negative Effect" : 4,
        "Positive Effect" : 0,
        "Quantity" : 4,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. -4 to that roll."
    },
    #Warriors and Druids Modifiers
    "+1/-1 WaD Modifier" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/+1-1WaDModifier.png',
        "Effect" : cardEffect.Draw2Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. DRAW 2 cards."
    },
    "+2/-1 WaD Modifier" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/+2-1WaDModifier.png',
        "Effect" : cardEffect.Draw1Modifier,
        "Positive Effect" : 2,
        "Negative Effect" : 1,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +2 or -1 to that roll. DRAW a card."
    },
    "+4 WaD Modifier" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/+4WaDModifier.png',
        "Effect" : cardEffect.DrawIfAboveModifier,
        "Positive Effect" : 4,
        "Negative Effect" : 0,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +4 to that roll. If the roll is modified above 12, DRAW a card."
    },
    "-4 WaD Modifier" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/-4WaDModifier.png',
        "Effect" : cardEffect.SearchDiscBelowMod,
        "Negative Effect" : 4,
        "Positive Effect" : 0,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. -4 that roll. If the roll is modified below 2, choose a card from the discard pile and add it to your hand."
    },
    #Berserkers and Necromancers Modifiers
    "+2/-2 BaN Modifier" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/+2-2BaNModifier.png',
        "Effect" : cardEffect.AtkBonusModifier,
        "Positive Effect" : 2,
        "Negative Effect" : 2,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +2 or -2 to that roll. If you are attacking a Monster card, +4 to that roll instead."
    },
    "+7 BaN Modifier" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/+7BaNModifier.png',
        "Effect" : cardEffect.DiscardHandModifier,
        "Positive Effect" : 7,
        "Negative Effect" : 0,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. DISCARD your hand. +7 to that roll. "
    },
    #Dragon Sorcerers Modifiers
    "+6 DS Modifier" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/+6DSModifier.png',
        "Effect" : cardEffect.Discard1Modifier,
        "Positive Effect" : 6,
        "Negative Effect" : 0,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice and DISCARD a card. +6 to that roll."
    },
    "-6 DS Modifier" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/-6DSModifier.png',
        "Effect" : cardEffect.Discard1Modifier,
        "Negative Effect" : 6,
        "Positive Effect" : 0,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice and DISCARD a card. -6 to that roll"
    },
    #KSE Modifiers
    "+1/-4 KSE Modifier" : {
        "Image" : 'src/card_images/KSE/Cards/+1-4KSEModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 4,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -4 to that roll."
    },
    "+2/-3 KSE Modifier" : {
        "Image" : 'src/card_images/KSE/Cards/+2-3KSEModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 2,
        "Negative Effect" : 3,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +2 or -3 to that roll."
    },
    "+3/-2 KSE Modifier" : {
        "Image" : 'src/card_images/KSE/Cards/+3-2KSEModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 3,
        "Negative Effect" : 2,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +3 or -2 to that roll."
    },
    "+4/-1 KSE Modifier" : {
        "Image" : 'src/card_images/KSE/Cards/+4-1KSEModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 4,
        "Negative Effect" : 1,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +4 or -1 to that roll."
    },
#Banner Quest Modifiers
    "Bard Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/bardModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Bard,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Bard in your Party, +3 or -3 to that roll instead."
    },
    "Berserker Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/berserkerModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Berserker,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Berserker in your Party, +3 or -3 to that roll instead."
    },
    "Druid Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/druidModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Druid,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Druid in your Party, +3 or -3 to that roll instead."
    },
    "Fighter Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/fighterModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Card Type" : cardType.Modifier,
        "Banner Quest Type" : heroClass.Fighter,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Fighter in your Party, +3 or -3 to that roll instead."
    },
    "Guardian Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/guardianModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Guardian,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Guardian in your Party, +3 or -3 to that roll instead."
    },
    "Necromancer Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/necromancerModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Necromancer,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Necromancer in your Party, +3 or -3 to that roll instead."
    },
    "Ranger Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/rangerModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Ranger,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Ranger in your Party, +3 or -3 to that roll instead."
    },
    "Thief Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/thiefModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Thief,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Thief in your Party, +3 or -3 to that roll instead."
    },
    "Warrior Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/warriorModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Warrior,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Warrior in your Party, +3 or -3 to that roll instead."
    },
    "Wizard Modifier" : {
        "Image" : 'src/card_images/BannerQuest/Cards/wizardModifier.png',
        "Effect" : cardEffect.Modifier,
        "Positive Effect" : 1,
        "Negative Effect" : 1,
        "Banner Quest Modifier" : True,
        "Banner Quest Type" : heroClass.Wizard,
        "Card Type" : cardType.Modifier,
        "Description" : "Play this card after any player (including you) rolls the dice. +1 or -1 to that roll. If you have a Wizard in your Party, +3 or -3 to that roll instead."
    },
#Magic
    "Call to the Fallen" : {
        "Image" : 'src/card_images/BaseGame/Cards/callToTheFallen.png',
        "Effect" : cardEffect.CallToTheFallen,
        "Card Type" : cardType.Magic,
        "Description" : "Search the discard pile for a Hero card and add it to your hand."
    },
    "Critical Boost" : {
        "Image" : 'src/card_images/BaseGame/Cards/criticalBoost.png',
        "Effect" : cardEffect.CriticalBoost,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "DRAW 3 cards and DISCARD a card."
    },
    "Destructive Spell" : {
        "Image" : 'src/card_images/BaseGame/Cards/destructiveSpell.png',
        "Effect" : cardEffect.DestructiveSpell,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD a card, then DESTROY a Hero card."
    },
    "Enchanted Spell" : {
        "Image" : 'src/card_images/BaseGame/Cards/enchantedSpell.png',
        "Effect" : cardEffect.EnchantedSpell,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "+2 to all of your rolls until the end of your turn."
    },
    "Entangling Trap" : {
        "Image" : 'src/card_images/BaseGame/Cards/entanglingTrap.png',
        "Effect" : cardEffect.EntanglingTrap,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD 2 cards, then STEAL a Hero card."
    },
    "Forced Exchange" : {
        "Image" : 'src/card_images/BaseGame/Cards/forcedExchange.png',
        "Effect" : cardEffect.ForcedExchange,
        "Card Type" : cardType.Magic,
        "Description" : "Choose a player. STEAL a Hero card from that player's Party, then move a Hero card from your Party to that player's Party.",
        "Ranked Description" : "Choose a player. TRADE Heroes with that player."
    },
    "Forceful Winds" : {
        "Image" : 'src/card_images/BaseGame/Cards/forcefulWinds.png',
        "Effect" : cardEffect.ForcefulWinds,
        "Card Type" : cardType.Magic,
        "Description" : "Return every equipped Item card to its respective player's hand."
    },
    "Winds of Change" : {
        "Image" : 'src/card_images/BaseGame/Cards/windsOfChange.png',
        "Effect" : cardEffect.WindsOfChange,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "Return an Item card equipped to any player's Hero card to that player's hand, then DRAW a card."
    },
    #Warriors and Druids Magic
    "Beast Call" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/beastCall.png',
        "Effect" : cardEffect.BeastCall,
        "Card Type" : cardType.Magic,
        "Description" : "Move all face-up Monster cards to the bottom of the Monster deck and flip the top 3 cards from the Monster deck face up. You may spend an extra action point this turn."
    },
    "Rapid Refresh" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/rapidRefresh.png',
        "Effect" : cardEffect.RapidRefresh,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD every card in your hand (if you have any) and DRAW 4 cards.",
        "Ranked Description" : "DISCARD every card in your hand and DRAW 4 cards."
    },
    #Berserkers and Necromancers Magic
    "Lightning Labrys" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/lightningLabrys.png',
        "Effect" : cardEffect.LightningLabrys,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD up to 3 cards. For each card discarded, choose a player. That player must SACRIFICE a Hero card."
    },
    "Mass Sacrifice" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/massSacrifice.png',
        "Effect" : cardEffect.MassSacrifice,
        "Quantity"    : 2,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD your hand, then DRAW 5 cards."
    },
    #Dragon Sorcerers Magic
    "Egg of Fortune" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/eggOfFortune.png',
        "Effect" : cardEffect.EggOfFortune,
        "Card Type" : cardType.Magic,
        "Description" : "DISCARD a card, then pull a card from each other player's hand."
    },
    #KSE Magic
    "Captivating Spell" : {
        "Image" : 'src/card_images/KSE/Cards/captivatingSpell.png',
        "Effect" : cardEffect.CaptivatingSpell,
        "Card Type" : cardType.Magic,
        "Description" : "+3 to all of your rolls until the end of your turn."
    },
    #Banner Quest Magic
    "Relic Amp" : {
        "Image" : 'src/card_images/BannerQuest/Cards/relicAmp.png',
        "Effect" : cardEffect.relicAmp,
        "Card Type" : cardType.Magic,
        "Description" : "For each item card in your Party, +2 to all of your rolls until the end of your turn."
    },
    "Synergy Boost" : {
        "Image" : 'src/card_images/BannerQuest/Cards/synergyBoost.png',
        "Effect" : cardEffect.synergyBoost,
        "Card Type" : cardType.Magic,
        "Description" : "Choose a class. For each Hero card in your Party of that class, +2 to all your rolls until the end of your turn."
    },
#Items
    #Masks
    "Bard Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/bardMask.png',
        "Effect" : cardEffect.Mask,
        "Card Type" : cardType.Item,
        "Mask Type" : heroClass.Bard,
        "Description" : "The equipped Hero card is considered a Bard instead of its original class."
    },
    "Fighter Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/fighterMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Fighter,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Fighter instead of its original class."
    },
    "Guardian Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/guardianMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Guardian,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Guardian instead of its original class."
    },
    "Ranger Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/rangerMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Ranger,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Ranger instead of its original class."
    },
    "Thief Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/thiefMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Thief,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Thief instead of its original class."
    },
    "Wizard Mask" : {
        "Image" : 'src/card_images/BaseGame/Cards/wizardMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Wizard,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Wizard instead of its original class."
    },
    "Druid Mask" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/druidMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Druid,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Druid instead of its original class."
    },
    "Warrior Mask" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/warriorMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Warrior,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Warrior instead of its original class."
    },
    "Berserker Mask" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/berserkerMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Berserker,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Berserker instead of its original class."
    },
    "Necromancer Mask" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/necromancerMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Necromancer,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Necromancer instead of its original class."
    },
    "Sorcerer Mask" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/sorcererMask.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.Sorcerer,
        "Card Type" : cardType.Item,
        "Description" : "The equipped Hero card is considered a Sorcerer instead of its original class."
    },
    "Prism Mask" : {
        "Image" : 'src/card_images/BannerQuest/Cards/prismMask.png',
        "Curse" : True,
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.NoClass,
        "Card Type" : cardType.Item,
        "Description" : "This Hero card has no class."
    },
    "Chaos Mask" : {
        "Image" : 'src/card_images/BannerQuest/Cards/chaosMask.png',
        "Curse" : True,
        "Effect" : cardEffect.Mask,
        "Card Type" : cardType.Item,
        "Description" : "When this card is equipped, roll to determine the equipped Hero card's class. This roll cannot be modified."
    },
    "Morph Mask" : {
        "Image" : 'src/card_images/BannerQuest/Cards/morphMask.png',
        "Curse" : True,
        "Effect" : cardEffect.Mask,
        "Card Type" : cardType.Item,
        "Description" : "When this card is equipped, roll a single dice to determine the equipped Hero card's class. This roll cannot be modified."
    },
    "Mask of Misfortune" : {
        "Image" : 'src/card_images/KSE/Cards/maskOfMisfortune.png',
        "Effect" : cardEffect.Mask,
        "Mask Type" : heroClass.NoClass,
        "Card Type" : cardType.Item,
        "Description" : "When this card is equipped, choose a class, The equipped Hero card is considered that class instead of its original class."
    },
    #Base Game Items
    "Decoy Doll" : {
        "Image" : 'src/card_images/BaseGame/Cards/decoyDoll.png',
        "Effect" : cardEffect.DecoyDoll,
        "Card Type" : cardType.Item,
        "Description" : "If the equipped Hero card would be sacrificed or destroyed, move this card to the discard pile instead."
    },
    "Particularly Rusty Coin" : {
        "Image" : 'src/card_images/BaseGame/Cards/particularlyRustyCoin.png',
        "Effect" : cardEffect.ParticularlyRustyCoin,
        "Quantity"    : 2,
        "Card Type" : cardType.Item,
        "Description" : "If you unsuccessfully roll to use the equipped Hero card's effect, DRAW a card."
    },
    "Really Big Ring" : {
        "Image" : 'src/card_images/BaseGame/Cards/reallyBigRing.png',
        "Effect" : cardEffect.ReallyBigRing,
        "Quantity"    : 2,
        "Card Type" : cardType.Item,
        "Description" : "Each time you roll to use the equipped Hero card's effect, +2 to your roll."
    },
    #Warriors and Druids Items
    "Bottomless Bag" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/bottomlessBag.png',
        "Effect" : cardEffect.BottomlessBag,
        "Card Type" : cardType.Item,
        "Description" : "You may roll to use the equipped Hero card's effect more than once per turn, at a cost of one action point for each roll to use."
    },
    "Even Bigger Ring" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/evenBiggerRing.png',
        "Effect" : cardEffect.EvenBiggerRing,
        "Card Type" : cardType.Item,
        "Description" : "Each time you roll to use the equipped Hero card's effect, +4 to your roll."
    },
    "Temporal Hourglass" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/temporalHourglass.png',
        "Effect" : cardEffect.TemporalHourglass,
        "Card Type" : cardType.Item,
        "Description" : "If you unsuccessfully roll to use the equipped Hero card's effect, you may spend an extra action point this turn."
    },
    #Berserkers and Necromancers Items
    "Biggest Ring Ever" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/biggestRingEver.png',
        "Effect" : cardEffect.BiggestRingEver,
        "Card Type" : cardType.Item,
        "Description" : "Each time you roll to use the equipped Hero card's effect, you may DISCARD up to 3 cards. For each card discarded, +2 to your roll."
    },
    "Goblet of Caffeination" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/gobletOfCaffeination.png',
        "Effect" : cardEffect.GobletOfCaffeination,
        "Card Type" : cardType.Item,
        "Description" : "If you unsuccessfully roll to use the equipped Hero card's effect, you may SACRIFICE this card, then roll to use that effect again immediately."
    },
    "Silver Lining" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/silverLining.png',
        "Effect" : cardEffect.SilverLining,
        "Card Type" : cardType.Item,
        "Description" : "If you unsuccessfully roll to use the equipped Hero card's effect, +2 to all of your rolls for the rest of your turn."
    },
    #KSE Items
    "Mysterious Feather" : {
        "Image" : 'src/card_images/KSE/Cards/mysteriousFeather.png',
        "Effect" : cardEffect.MysteriousFeather,
        "Card Type" : cardType.Item,
        "Description" : "Each time you roll to use this Hero card's effect, you may DISCARD a card. If you do, +3 to your roll."
    },
    #HereToSleigh Items
    "Freshly Sharpened Skates" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/FreshlySharpenedSkates.png',
        "Effect" : cardEffect.FreshlySharpenedSkates,
        "Card Type" : cardType.Item,
        "Description" : "If you successfully roll to use the equipped Hero card's effect, you may EXCHANGE a Gift card."
    },
    "Milk and Cookies" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/MilkAndCookies.png',
        "Effect" : cardEffect.MilkAndCookies,
        "Card Type" : cardType.Item,
        "Description" : "If you successfully roll to use the equipped Hero card's effect, you may EXCHANGE a Gift card."
    },
    
    #Base Game Curses
    "Curse of the Snake's Eyes" : {
        "Image" : 'src/card_images/BaseGame/Cards/curseOfTheSnakesEyes.png',
        "Curse" : True,
        "Effect" : cardEffect.CurseOfTheSnakesEyes,
        "Quantity"    : 2,
        "Card Type" : cardType.Item,
        "Description" : "Each time you roll to use the equipped Hero card's effect, -2 to your roll."
    },
    "Sealing Key" : {
        "Image" : 'src/card_images/BaseGame/Cards/sealingKey.png',
        "Curse" : True,
        "Card Type" : cardType.Item,
        "Effect" : cardEffect.SealingKey,
        "Description" : "You cannot use the equipped Hero card's effect."
    },
    "Suspiciously Shiny Coin" : {
        "Image" : 'src/card_images/BaseGame/Cards/suspiciouslyShinyCoin.png',
        "Curse" : True,
        "Effect" : cardEffect.SuspiciouslyShinyCoin,
        "Card Type" : cardType.Item,
        "Description" : "If you successfully roll to use the equipped Hero Card's effect, DISCARD a card."
    },
    #Warriors and Druids Curses
    "Cursed Glove" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/cursedGlove.png',
        "Curse" : True,
        "Effect" : cardEffect.CursedGlove,
        "Card Type" : cardType.Item,
        "Description" : "If another Hero card in your Party is stolen, move the equipped Hero card to the Party of the player who stole it as well."
    },
    "Soul Tether" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/soulTether.png',
        "Curse" : True,
        "Effect" : cardEffect.SoulTether,
        "Card Type" : cardType.Item,
        "Description" : "If any Hero card in your Party is sacrificed for destroyed, SACRIFICED the equipped Hero card."
    },
    #Berserkers and Necromancers Curses
    "Dragon's Bile" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/dragonsBile.png',
        "Curse" : True,
        "Effect" : cardEffect.DragonsBile,
        "Card Type" : cardType.Item,
        "Description" : "If you unsuccessfully roll to use the equipped Hero card's effect, SACRIFICE a Hero card."
    },
    "Soulbound Grimoire" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/soulboundGrimoire.png',
        "Curse" : True,
        "Effect" : cardEffect.SoulboundGrimoire,
        "Card Type" : cardType.Item,
        "Description" : "Rolling to use the equipped Hero card's effect costs 2 action points."
    },
    #Gifts
    "Bag of Holding Gifts" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/BagOfHoldingGifts.png',
        "Effect" : cardEffect.BagOfHoldingGifts,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "When this card enters your Stockpile, DRAW 2 cards."
    },
    "EZ Mix Potions" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/EZMixPotions.png',
        "Effect" : cardEffect.EZMixPotions,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "On your first roll on each of your turns, +1 to your roll for each Gift card in your Stockpile."
    },
    "Mythical Mystery" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/MythicalMystery.png',
        "Effect" : cardEffect.MythicalMystery,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "When this card enters your Stockpile, each other player must return a Hero card in their Party to their hand."
    },
    "Rudolph's Nose" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/RudolphsNose.png',
        "Effect" : cardEffect.RudolphsNose,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "When this card enters your Stockpile, you may play a Hero or Item card from your hand immediately."
    },
    "Snows of Time" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/SnowsofTime.png',
        "Effect" : cardEffect.SnowsofTime,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "When this card enters your Stockpile, look at the top 3 cards of the deck. Add one to your hand, then return the other two to the top of the deck in any order"
    },
    "The Gift of Destruction" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/TheGiftofDestruction.png',
        "Effect" : cardEffect.TheGiftofDestruction,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : "When this card enters your Stockpile, each other player must DISCARD a card."
    },
    "Warm Socks" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/WarmSocks.png',
        "Effect" : cardEffect.WarmSocks,
        "Card Type" : cardType.Item,
        "Gift Type" : "Good",
        "Description" : ""
    },
    # "" : {
    #     "Image" : '',
    #     "Effect" : cardEffect.,
    #     "Card Type" : cardType.Item,
    #     "Gift Type" : "Good",
    #     "Description" : ""
    # },
    #Here to Sleigh Curses
    "Endless Unwrapping" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/EndlessUnwrapping.png',
        "Effect" : cardEffect.EndlessUnwrapping,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "When this card enters your Stockpile, each other player may DRAW a card."
    },
    "Gag Gift" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/GagGift.png',
        "Effect" : cardEffect.GagGift,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "When this card enters your Stockpile, SACRIFICE a card."
    },
    "Lump of Coal" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/LumpofCoal.png',
        "Effect" : cardEffect.LumpofCoal,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : ""
    },
    "Mint Condition Mittens" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/MintConditionMittens.png',
        "Effect" : cardEffect.MintConditionMittens,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "Each time your roll to use a Hero card's effect, -1 to your roll."
    },
    "Potluck Surprise" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/PotluckSurprise.png',
        "Effect" : cardEffect.PotluckSurprise,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "When this card enters your Stockpile, DISCARD a card."
    },
    "Really Itchy Sweater" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/ReallyItchySweater.png',
        "Effect" : cardEffect.ReallyItchySweater,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "If this Gift card is in your Stockpile, you must have 4 Good Gift cards in your Stockpile instead of 3 to win the game."
    },
    "Watchful Medallion" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/WatchfulMedallion.png',
        "Effect" : cardEffect.WatchfulMedallion,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "Each time you roll 11 or more (including Modifier cards) on your turn, SACRIFICE a card."
    },
    "White Elephant" : {
        "Image" : 'src/card_images/HereToSleigh/Gifts/WhiteElephant.png',
        "Effect" : cardEffect.WhiteElephant,
        "Card Type" : cardType.Item,
        "Gift Type" : "Bad",
        "Description" : "This Gift card cannot be exchanged."
    },
    
#Heroes
    "Bad Axe" : {
        "Image" : 'src/card_images/BaseGame/Cards/badAxe.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.BadAxe,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY a Hero card."
    },
    "Bear Claw" : {
        "Image" : 'src/card_images/BaseGame/Cards/bearClaw.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.PullCard,
        "Pull Type" : cardType.Hero,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If it is a Hero card, pull a second card from that player's hand."
    },
    "Beary Wise" : {
        "Image" : 'src/card_images/BaseGame/Cards/bearyWise.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.BearyWise,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Each other player must DISCARD a card. Choose one of the discarded cards and add it to your hand."
    },
    "Fury Knuckle" : {
        "Image" : 'src/card_images/BaseGame/Cards/furyKnuckle.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.PullCard,
        "Pull Type" : cardType.Challenge,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If it is a Challenge card, pull a second card from that player's hand."
    },
    "Heavy Bear" : {
        "Image" : 'src/card_images/BaseGame/Cards/heavyBear.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.ForceDiscard,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a player. That player must DISCARD 2 cards."
    },
    "Pan Chucks" : {
        "Image" : 'src/card_images/BaseGame/Cards/panChucks.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.PanChucks,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 2 cards. If at least one of those cards is a Challenge card, you may reveal it, then DESTROY a Hero card."
    },
    "Qi Bear" : {
        "Image" : 'src/card_images/BaseGame/Cards/qiBear.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.QiBear,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "DISCARD up to 3 cards. For each card discarded, DESTROY a Hero card."
    },
    "Tough Teddy" : {
        "Image" : 'src/card_images/BaseGame/Cards/toughTeddy.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.ToughTeddy,
        "Effect Roll" : 4,
        "Card Type" : cardType.Hero,
        "Description" : "Each other player with a Fighter in their Party must DISCARD a card."
    },
    "Dodgy Dealer" : {
        "Image" : 'src/card_images/BaseGame/Cards/dodgyDealer.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.DodgyDealer,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Trade hands with another player."
    },
    "Fuzzy Cheeks" : {
        "Image" : 'src/card_images/BaseGame/Cards/fuzzyCheeks.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.FuzzyCheeks,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card and play a Hero card from your hand immediately."
    },
    "Greedy Cheeks" : {
        "Image" : 'src/card_images/BaseGame/Cards/greedyCheeks.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.GreedyCheeks,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Each other player must give you a card from their hand." #If they can
    },
    "Lucky Bucky" : {
        "Image" : 'src/card_images/BaseGame/Cards/luckyBucky.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.LuckyBucky,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If that card is a Hero card, you may play it immediately."
    },
    "Mellow Dee" : {
        "Image" : 'src/card_images/BaseGame/Cards/mellowDee.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.MellowDee,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card. If that card is a Hero card, you may play it immediately."
    },
    "Napping Nibbles" : {
        "Image" : 'src/card_images/BaseGame/Cards/nappingNibbles.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.NoEffect,
        "Effect Roll" : 2,
        "Card Type" : cardType.Hero,
        "Description" : "Do nothing."
    },
    "Peanut" : {
        "Image" : 'src/card_images/BaseGame/Cards/peanut.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.Draw2,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 2 cards."
    },
    "Tipsy Tootie" : {
        "Image" : 'src/card_images/BaseGame/Cards/tipsyTootie.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.TipsyTootie,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a player. STEAL a Hero card from that player's Party and move this card to that player's Party.",
        "Ranked Description" : "Choose a player. TRADE this card with a Hero card in that player's Party."
    },
    "Calming Voice" : {
        "Image" : 'src/card_images/BaseGame/Cards/calmingVoice.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.CalmingVoice,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Hero cards in your Party cannot be stolen until your next turn."
    },
    "Guiding Light" : {
        "Image" : 'src/card_images/BaseGame/Cards/guidingLight.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.SearchDiscard,
        "Search Target" : cardType.Hero,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for a Hero card and add it to your hand."
    },
    "Holy Curselifter" : {
        "Image" : 'src/card_images/BaseGame/Cards/holyCurselifter.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.HolyCurselifter,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Return a Cursed Item card equipped to a Hero card in your Party to your hand."
    },
    "Iron Resolve" : {
        "Image" : 'src/card_images/BaseGame/Cards/ironResolve.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.IronResolve,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Cards you play cannot be challenged for the rest of your turn."
    },
    "Mighty Blade" : {
        "Image" : 'src/card_images/BaseGame/Cards/mightyBlade.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.MightyBlade,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Hero cards in your Party cannot be destroyed until your next turn."
    },
    "Radiant Horn" : {
        "Image" : 'src/card_images/BaseGame/Cards/radiantHorn.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.SearchDiscard,
        "Search Target" : cardType.Modifier,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for a Modifier card and add it to your hand"
    },
    "Vibrant Glow" : {
        "Image" : 'src/card_images/BaseGame/Cards/vibrantGlow.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.VibrantGlow,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "+5 to all of your rolls until the end of your turn."
    },
    "Wise Shield" : {
        "Image" : 'src/card_images/BaseGame/Cards/wiseShield.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.WiseShield,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "+3 to all of your rolls until the end of your turn."
    },
    "Bullseye" : {
        "Image" : 'src/card_images/BaseGame/Cards/bullseye.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.Bullseye,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Look at the top 3 cards of the deck. Add one to your hand, then return the other two to the top of the deck in any order."
    },
    "Hook" : {
        "Image" : 'src/card_images/BaseGame/Cards/hook.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.Hook,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Play an Item card from your hand immediately and DRAW a card."
    },
    "Lookie Rookie" : {
        "Image" : 'src/card_images/BaseGame/Cards/lookieRookie.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.SearchDiscard,
        "Search Target" : cardType.Item,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for an Item card and add it to your hand."
    },
    "Quick Draw" : {
        "Image" : 'src/card_images/BaseGame/Cards/quickDraw.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.QuickDraw,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Draw 2 cards. If at least one of those cards is an Item card, you may play one of them immediately."
    },
    "Serious Grey" : {
        "Image" : 'src/card_images/BaseGame/Cards/seriousGrey.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.SeriousGrey,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY a Hero card and DRAW a card."
    },
    "Sharp Fox" : {
        "Image" : 'src/card_images/BaseGame/Cards/sharpFox.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.SharpFox,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Look at another player's hand."
    },
    "Wildshot" : {
        "Image" : 'src/card_images/BaseGame/Cards/wildshot.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.Wildshot,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 3 cards and DISCARD a card."
    },
    "Wily Red" : {
        "Image" : 'src/card_images/BaseGame/Cards/wilyRed.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.WilyRed,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW cards until you have 7 cards in your hand."
    },
    "Kit Napper" : {
        "Image" : 'src/card_images/BaseGame/Cards/kitNapper.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.StealHero,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "STEAL a Hero card."
    },
    "Meowzio" : {
        "Image" : 'src/card_images/BaseGame/Cards/meowzio.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.Meowzio,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a player. STEAL a Hero card from that player's Party and pull a card from that player's hand."
    },
    "Plundering Puma" : {
        "Image" : 'src/card_images/BaseGame/Cards/plunderingPuma.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.PlunderingPuma,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Pull 2 cards from another player's hand. That player may DRAW a card."
    },
    "Shurikitty" : {
        "Image" : 'src/card_images/BaseGame/Cards/shurikitty.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.Shurikitty,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY a Hero card. If that Hero card had an item card equipped to it, add that item card to your hand instead of moving it to the discard pile."
    },
    "Silent Shadow" : {
        "Image" : 'src/card_images/BaseGame/Cards/silentShadow.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.SilentShadow,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Look at another player's hand. Choose a card and add it to your hand."
    },
    "Slippery Paws" : {
        "Image" : 'src/card_images/BaseGame/Cards/slipperyPaws.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.SlipperyPaws,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Pull 2 cards from another player's hand, then DISCARD one of those cards."
    },
    "Sly Pickings" : {
        "Image" : 'src/card_images/BaseGame/Cards/slyPickings.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.PullAndPlay,
        "Search Target" : cardType.Item,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If that card is an item card, you may play it immediately."
    },
    "Smooth Mimimeow" : {
        "Image" : 'src/card_images/BaseGame/Cards/smoothMimimeow.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.SmoothMimimeow,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from the hand of each other player with a Thief in their Party."
    },
    "Bun Bun" : {
        "Image" : 'src/card_images/BaseGame/Cards/bunBun.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.BunBun,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for a Magic card and add it to your hand."
    },
    "Buttons" : {
        "Image" : 'src/card_images/BaseGame/Cards/buttons.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.PullAndPlay,
        "Search Target" : cardType.Magic,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If it is a Magic card, you may play it immediately."
    },
    "Fluffy" : {
        "Image" : 'src/card_images/BaseGame/Cards/fluffy.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Fluffy,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY 2 Hero cards."
    },
    "Hopper" : {
        "Image" : 'src/card_images/BaseGame/Cards/hopper.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Hopper,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a player. That player must SACRIFICE a Hero card."
    },
    "Snowball" : {
        "Image" : 'src/card_images/BaseGame/Cards/snowball.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Snowball,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card. If it is a Magic card, you may play it immediately and DRAW a second card."
    },
    "Spooky" : {
        "Image" : 'src/card_images/BaseGame/Cards/spooky.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Spooky,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "Each other player must SACRIFICE a Hero card."
    },
    "Whiskers" : {
        "Image" : 'src/card_images/BaseGame/Cards/whiskers.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Whiskers,
        "Effect Roll" : 11,
        "Card Type" : cardType.Hero,
        "Description" : "STEAL a Hero card and DESTROY a Hero card."
    },
    "Wiggles" : {
        "Image" : 'src/card_images/BaseGame/Cards/wiggles.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Wiggles,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "STEAL a Hero and roll to use its effect immediately"
    },
    #Warriors and Druids
    "Big Buckley" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/bigBuckley.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.BigBuckley,
        "Effect Roll" : 8,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "ATTACK a Monster card immediately. (You must still meet its Party requirement.)"
    },
    "Buck Omens" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/buckOmens.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.BuckOmens,
        "Effect Roll" : 6,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "Look at another player's hand. Choose a Hero card from their hand (if they have one) and bring it into your Party."
    },
    "Doe Fallow" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/doeFallow.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.DoeFallow,
        "Effect Roll" : 7,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE a Hero card, then DRAW cards until you have 7 cards in your hand."
    },
    "Glowing Antler" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/glowingAntler.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.Play2,
        "Search Target" : cardType.Magic,
        "Effect Roll" : 7,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "You may play up to 2 Magic cards immediately."
    },
    "Maegisty" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/maegisty.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.Maegisty,
        "Effect Roll" : 7,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "Until your next turn, if a Hero card in your Party would be sacrificed or destroyed, return it to your hand instead."
    },
    "Magus Moose" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/magusMoose.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.MagusMoose,
        "Effect Roll" : 5,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for a Hero card and add it to your hand, then play it immediately."
    },
    "Majestelk" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/majestelk.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.Majestelk,
        "Effect Roll" : 7,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE a Hero card. +5 or -5 to each of your rolls until your next turn."
    },
    "Stagguard" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/stagguard.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.Stagguard,
        "Effect Roll" : 8,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "No other player can play Modifier cards until the end of your turn."
    },
    "Agile Dagger" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/agileDagger.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.Play2,
        "Search Target" : cardType.Item,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "You may play up to 2 Item cards immediately."
    },
    "Blinding Blade" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/blindingBlade.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.BlindingBlade,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Choose any player. Return all equipped Item cards in that player's Party to your hand."
    },
    "Critical Fang" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/criticalFang.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.CriticalFang,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "+4 to your rolls to ATTACK a Monster card until the end of your turn."
    },
    "Hardened Hunter" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/hardenedHunter.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.HardenedHunter,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card for each Monster card in each other player's Party."
    },
    "Looting Lupo" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/lootingLupo.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.LootingLupo,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card for each Item card equipped to a Hero card in your Party."
    },
    "Silent Shield" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/silentShield.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.SilentShield,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "For the rest of your turn, if you SACRIFICE or DESTROY a Hero card, you may search the discard pile for a Hero card and add it to your hand."
    },
    "Tenacious Timber" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/tenaciousTimber.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.TenaciousTimber,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "For each Monster card in your Party, STEAL a Hero."
    },
    "Wolfgang Pack" : {
        "Image" : 'src/card_images/WarriorsAndDruids/Cards/wolfgangPack.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.WolfgangPack,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "For each other Hero card in your party, +1 to all of your rolls until the end of your turn."
    },
    #Berserkers and Necromancers
    "Bark Hexer" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/barkHexer.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.BarkHexer,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "DISCARD a card. Each other player must DISCARD 2 cards."
    },
    "Beholden Retriever" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/beholdenRetriever.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.BeholdenRetriever,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE a Hero card. Search the discard pile for a Hero or Item card and add it to your hand, then play it immediately."
    },
    "Bone Collector" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/boneCollector.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.BoneCollector,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE an Item card. Search the discard pile for a Hero card and add it to your hand, then play it immediately."
    },
    "Boston Terror" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/bostonTerror.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.BostonTerror,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a player. That player may give you a card from their hand. If they do not, you may choose 2 cards from the discard pile and add them to your hand."
    },
    "Grim Pupper" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/grimPupper.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.GrimPupper,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Each player (including you) must SACRIFICE a card."
    },
    "Hollow Husk" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/hollowHusk.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.HollowHusk,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Look at another player's hand. Choose a Magic card (if they have one) and add it to your hand. You may play it immediately."
    },
    "Perfect Vessel" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/perfectVessel.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.PerfectVessel,
        "Effect Roll" : 4,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE this card, then STEAL a Hero card."
    },
    "Shadow Saint" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/shadowSaint.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.ShadowSaint,
        "Effect Roll" : 5,
        "Card Type" : cardType.Hero,
        "Description" : "DISCARD a Modifier card. No other player can play Modifier cards until the end of your turn."
    },
    "Annihilator" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/annihilator.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.Annihilator,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for a Challenge card and add it to your hand."
    },
    "Brawling Spirit" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/brawlingSpirit.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.BrawlingSpirit,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Each player (including you) with more than 3 cards in their Party must SACRIFICE a card"
    },
    "Gruesome Gladiator" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/gruesomeGladiator.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.GruesomeGladiator,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "Look at each other player's hand. Choose a card from each player's hand and add it to your hand."
    },
    "Meowntain" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/meowntain.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.Meowntain,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE a card. +5 to all of your rolls until the end of your turn."
    },
    "Rabid Beast" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/rabidBeast.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.RabidBeast,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE any number of cards, then DESTROY the same number of cards."
    },
    "Roaryal Guard" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/roaryalGuard.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.RoaryalGuard,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a Class. Return every Hero card of that Class to its respective player's hand."
    },
    "Vicious Wildcat" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/viciousWildcat.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.ViciousWildcat,
        "Effect Roll" : 12,
        "Card Type" : cardType.Hero,
        "Description" : "SLAY any Monster card, then end your turn."
    },
    "Unbridled Fury" : {
        "Image" : 'src/card_images/BerserkersAndNecromancers/Cards/unbridledFury.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.UnbridledFury,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY a Hero card. If that Hero card is a Berserker, you may spend an extra action point this turn."
    },
    #Dragon Sorcerers
    "Dragalter" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/dragalter.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Dragalter,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "DISCARD a Modifier card. You may apply that Modifier card's effect to all of your rolls for the rest of this turn."
    },
    "Dystortivern" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/dystortivern.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Dystortivern,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "Trade Party Leader cards with another player."
    },
    "Extraga" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/extraga.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Extraga,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Each player (including you) must return any other Sorcerers in their Party to their hand."
    },
    "Luut" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/luut.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Luut,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "STEAL an Item card and equip it to a Hero card in your Party."
    },
    "Mirroryu" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/mirroryu.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Mirroryu,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Roll to use the effect of any Hero card in your Party immediately. +3 to that roll."
    },
    "Oracon" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/oracon.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Oracon,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If it is a Modifier card, that player must SACRIFICE a Hero card."
    },
    "Renovern" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/renovern.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Renovern,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Search the discard pile for an Item card and play it immediately."
    },
    "Shamanaga" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/shamanaga.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Shamanaga,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a Hero card from the discard pile. Bring that Hero card into your Party, roll to use its effect immediately, then SACRIFICE it."
    },
    "Smok" : {
        "Image" : 'src/card_images/DragonSorcerers/Cards/smok.png',
        "Class" : heroClass.Sorcerer,
        "Effect" : cardEffect.Smok,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 2 cards. If at least one of those cards is a Magic card, you may reveal it, then spend an extra action point this turn."
    },
    #KSE
    "Bearserker" : {
        "Image" : 'src/card_images/KSE/Cards/bearserker.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.Bearserker,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "Choose any player. That player must DISCARD all cards in their hand and DRAW 3 cards."
    },
    "Complex Illusion" : {
        "Image" : 'src/card_images/KSE/Cards/complexIllusion.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.ComplexIllusion,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 2 cards. If at least one of those cards is a Modifier card, you may reveal it, then spend an extra action point this turn."
    },
    "Enchantler" : {
        "Image" : 'src/card_images/KSE/Cards/enchantler.png',
        "Class" : heroClass.Druid,
        "Effect" : cardEffect.Enchantler,
        "Effect Roll" : 7,
        "Negative Roll" : True,
        "Card Type" : cardType.Hero,
        "Description" : "DISCARD any number of cards. +2 to all of your rolls for the rest of your turn for each card discarded."
    },
    "Hamlet" : {
        "Image" : 'src/card_images/KSE/Cards/hamlet.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.Hamlet,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Each player (including you) must return any other Bards in their Party to their hand."
    },
    "Hoodwink" : {
        "Image" : 'src/card_images/KSE/Cards/hoodwink.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.Hoodwink,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "Swap the item cards equipped to any 2 Hero cards."
    },
    "Purring Bandit" : {
        "Image" : 'src/card_images/KSE/Cards/purringBandit.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.PurringBandit,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from each player's hand with more cards in it than your hand."
    },
    "Nimble Gray" : {
        "Image" : 'src/card_images/KSE/Cards/nimbleGray.png',
        "Class" : heroClass.Warrior,
        "Effect" : cardEffect.NimbleGray,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "You may ATTACK any Monster card this turn even if you do not meet its Party requirement."
    },
    "Mimi" : {
        "Image" : 'src/card_images/KSE/Cards/mimi.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Mimi,
        "Effect Roll" : 4,
        "Card Type" : cardType.Hero,
        "Description" : "Choose a Hero card in any player's Party. Mimi's effect is that Hero card's effect (including roll cost) until the end of your turn. You may roll to use that effect immediately."
    },
    #Here to Sleigh
    "Gift Bearer" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/GiftBearer.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.GiftBearer,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Description" : "REGIFT a Gift card."
    },
    "Santa Claws" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/SantaClaws.png',
        "Class" : heroClass.Fighter,
        "Effect" : cardEffect.SantaClaws,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW 2 cards. If at least one of those cards is a Challenge card, you may reveal it, then add the top card from the Gift deck to your Stockpile."
    },
    "Christmas Carol" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/ChristmasCarol.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.ChristmasCarol,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "+1 to all your rolls for each Gift card in your Stockpile until the end of your turn."
    },
    "Lil' Drummer Bard" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/LilDrummerBard.png',
        "Class" : heroClass.Bard,
        "Effect" : cardEffect.LilDrummerBard,
        "Effect Roll" : 8,
        "Card Type" : cardType.Hero,
        "Description" : "EXCHANGE a Gift card."
    },
    "Shiny Nose" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/ShinyNose.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.ShinyNose,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Each time you roll to ATTACK a Monster card, +1 to your roll for each Gift card in your Stockpile until the end of your turn."
    },
    "Snow Slinger" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/SnowSlinger.png',
        "Class" : heroClass.Guardian,
        "Effect" : cardEffect.SnowSlinger,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card and spend an extra action point this turn."
    },
    "Prancer" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/Prancer.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.Prancer,
        "Effect Roll" : 11,
        "Card Type" : cardType.Hero,
        "Description" : "DESTROY a Hero card, then add the top card from the Gift deck to your Stockpile."
    },
    "Shooting Star" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/ShootingStar.png',
        "Class" : heroClass.Ranger,
        "Effect" : cardEffect.ShootingStar,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "DRAW a card. If that card is a Hero card, you may reveal it, then add the top card from the Gift deck to your Stockpile."
    },
    "Fireplace Fugitive" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/FireplaceFugitive.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.FireplaceFugitive,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "Pull a card from another player's hand. If that card is a Hero card, you may reveal it, then add the top card from the Gift deck to your Stockpile."
    },
    "Gift Bag Bandit" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/GiftBagBandit.png',
        "Class" : heroClass.Thief,
        "Effect" : cardEffect.GiftBagBandit,
        "Effect Roll" : 9,
        "Card Type" : cardType.Hero,
        "Description" : "REGIFT or EXCHANGE a Gift card."
    },
    "Evergreen" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/Evergreen.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.Evergreen,
        "Effect Roll" : 10,
        "Card Type" : cardType.Hero,
        "Description" : "REGIFT a Gift card, then DESTROY a Hero card."
    },
    "Holly Jolly" : {
        "Image" : 'src/card_images/HereToSleigh/Cards/HollyJolly.png',
        "Class" : heroClass.Wizard,
        "Effect" : cardEffect.HollyJolly,
        "Effect Roll" : 6,
        "Card Type" : cardType.Hero,
        "Description" : "SACRIFICE a Hero card, then EXCHANGE a Gift card."
    },
    
    #Banner Quest
    "Bone Bruiser" : {
        "Image" : 'src/card_images/BannerQuest/Cards/boneBruiser.png',
        "Class" : heroClass.Necromancer,
        "Secondary Class" : heroClass.Berserker,
        "Token Type" : heroClass.Necromancer,
        "Effect" : cardEffect.boneBruiser,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Necromancer token to it.",
        "Description" : "Switch this Hero card's class from Necromancer to Berserker or from Berserker to Necromancer."
    },
    "Crushing Crusader" : {
        "Image" : 'src/card_images/BannerQuest/Cards/crushingCrusader.png',
        "Class" : heroClass.Guardian,
        "Secondary Class" : heroClass.Fighter,
        "Token Type" : heroClass.Guardian,
        "Effect" : cardEffect.crushingCrusader,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Guardian token to it.",
        "Description" : "Switch this Hero card's class from Guardian to Fighter or from Fighter to Guardian"
    },
    "Deft Paw" : {
        "Image" : 'src/card_images/BannerQuest/Cards/deftPaw.png',
        "Class" : heroClass.Ranger,
        "Secondary Class" : heroClass.Thief,
        "Token Type" : heroClass.Ranger,
        "Effect" : cardEffect.deftPaw,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Ranger token to it.",
        "Description" : "Switch this Hero card's class from Ranger to Thief or from Thief to Ranger."
    },
    "Grave Howl" : {
        "Image" : 'src/card_images/BannerQuest/Cards/graveHowl.png',
        "Class" : heroClass.Berserker,
        "Secondary Class" : heroClass.Necromancer,
        "Token Type" : heroClass.Berserker,
        "Effect" : cardEffect.graveHowl,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Berserker token to it.",
        "Description" : "Switch this Hero card's class from Berserker to Necromancer or from Necromancer to Berserker."
    },
    "Loopy Lyricist" : {
        "Image" : 'src/card_images/BannerQuest/Cards/loopyLyricist.png',
        "Class" : heroClass.Bard,
        "Secondary Class" : heroClass.Wizard,
        "Token Type" : heroClass.Bard,
        "Effect" : cardEffect.loopyLyricist,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Bard token to it.",
        "Description" : "Switch this Hero car's class from Bard to Wizard or from Wizard to Bard."
    },
    "Mystical Melody" : {
        "Image" : 'src/card_images/BannerQuest/Cards/mysticalMelody.png',
        "Class" : heroClass.Wizard,
        "Secondary Class" : heroClass.Bard,
        "Token Type" : heroClass.Wizard,
        "Effect" : cardEffect.mysticalMelody,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Wizard token to it.",
        "Description" : "Switch this Hero card's class from Wizard to Bard or from Bard to Wizard."
    },
    "Shadow Striker" : {
        "Image" : 'src/card_images/BannerQuest/Cards/shadowStriker.png',
        "Class" : heroClass.Thief,
        "Secondary Class" : heroClass.Ranger,
        "Token Type" : heroClass.Thief,
        "Effect" : cardEffect.shadowStriker,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Thief token to it.",
        "Description" : "Switch this Hero card's class from Thief to Ranger or from Ranger to Thief."
    },
    "Thorn Blade" : {
        "Image" : 'src/card_images/BannerQuest/Cards/thornBlade.png',
        "Class" : heroClass.Warrior,
        "Secondary Class" : heroClass.Druid,
        "Token Type" : heroClass.Warrior,
        "Effect" : cardEffect.thornBlade,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Warrior token to it.",
        "Description" : "Switch this Hero card's class from Warrior to Druid or from Druid to Warrior."
    },
    "Ursine Protector" : {
        "Image" : 'src/card_images/BannerQuest/Cards/ursineProtector.png',
        "Class" : heroClass.Fighter,
        "Secondary Class" : heroClass.Guardian,
        "Token Type" : heroClass.Fighter,
        "Effect" : cardEffect.ursineProtector,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Fighter token to it.",
        "Description" : "Switch this Hero card's class from Fighter to Guardian or from Guardian to Fighter"
    },
    "Wild Hooves" : {
        "Image" : 'src/card_images/BannerQuest/Cards/wildHooves.png',
        "Class" : heroClass.Warrior,
        "Secondary Class" : heroClass.Druid,
        "Token Type" : heroClass.Warrior,
        "Effect" : cardEffect.wildHooves,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Warrior token to it.",
        "Description" : "Switch this Hero card's class from Druid to Warrior or from Warrior to Druid."
    },
    #Vinyl Exclusive Cards
    "Howl of the Dead" : {
        "Image" : 'src/card_images/KSE/VinylExclusives/howlOfTheDead.png',
        "Class" : heroClass.Necromancer,
        "Effect" : cardEffect.howlOfTheDead,
        "Effect Roll" : 7,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Warrior token to it.",
        "Description" : "DISCARD a Hero or Item card. If you DISCARD a Hero card, DESTROY a Hero card. If you DISCARD an Item card, add a Hero card from the discard pile to your hand."
    },
    "Reigning King" : {
        "Image" : 'src/card_images/KSE/VinylExclusives/reigningKing.png',
        "Class" : heroClass.Berserker,
        "Effect" : cardEffect.reigningKing,
        "Effect Roll" : 11,
        "Card Type" : cardType.Hero,
        "Second Description" : "When this card enters your Party, add a Warrior token to it.",
        "Description" : "Choose a Class, DESTROY all Hero cards of that Class."
    },
}

#Banners
Banners = {
    "None" : {
        "Description" : "placeholder"
    },
    "Bard Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/bardBanner.png',
        "Banner": bannerType.Bard,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Bard, 
        "Description": "Once per turn on your turn, you may DISCARD a card, then roll to use the effect of any Hero card in your Party immediately."
    },
    "Berserker Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/BerserkerBanner.png',
        "Banner": bannerType.Berserker,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Berserker, 
        "Description": "Once per turn on your turn, you may DISCARD 3 cards, then ATTACK a Monster card immediately. (You must still meet the Party requirements listed on that Monster card to attack it.)"
    },
    "Druid Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/DruidBanner.png',
        "Banner": bannerType.Druid,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Druid, 
        "Description": "Once per turn on your turn, you my DISCARD 2 cards, then DRAW 2 cards."
    },
    "Fighter Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/FighterBanner.png',
        "Banner": bannerType.Fighter,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Fighter, 
        "Description": "Once per turn on your turn, you may DISCARD 2 cards, then DESTROY a Hero card."
    },
    "Guardian Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/GuardianBanner.png',
        "Banner": bannerType.Guardian,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Guardian, 
        "Description": "Once per turn on your turn, you may DISCARD a card, then search the discard pile for a Modifier card and add it to your hand."
    },
    "Hunter's Trophy Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/HuntersTrophyBanner.png',
        "Banner": bannerType.Hunter,
        "Requirement Amount": 1,
        "Requirement Type": 12, #There is no heroClass.Hunter, so I am using 12 since it works the same
        "Description": "Once per turn on your turn, +1 to your roll when you roll to ATTACK a Monster card."
    },
    "Necromancer Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/NecromancerBanner.png',
        "Banner": bannerType.Necromancer,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Necromancer, 
        "Description": "Once per turn on your turn, you may DISCARD 2 cards, then search the discard pile for a Hero card and add it to your hand. Play it immediately."
    },
    "Ranger Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/RangerBanner.png',
        "Banner": bannerType.Ranger,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Ranger, 
        "Description": "Once per turn on your turn, you may DRAW a card."
    },
    "Thief Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/ThiefBanner.png',
        "Banner": bannerType.Thief,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Thief, 
        "Description": "Once per turn on your turn, you may DISCARD 3 cards, then STEAL a Hero card."
    },
    "Warrior Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/WarriorBanner.png',
        "Banner": bannerType.Warrior,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Warrior, 
        "Description": "Once per turn on your turn, you may DISCARD a card, then play an Item card immediately."
    },
    "Wizard Banner": {
        "Image": 'src/card_images/BannerQuest/Banners/WizardBanner.png',
        "Banner": bannerType.Wizard,
        "Requirement Amount": 3,
        "Requirement Type": heroClass.Wizard, 
        "Description": "Once per turn on your turn, you may DISCARD a card, then play a Magic card immediately."
    },
}

#Main Deck, list of cards in the base game
mainDeck = [
    "Dodgy Dealer",
    "Fuzzy Cheeks",
    "Greedy Cheeks",
    "Lucky Bucky",
    "Mellow Dee",
    "Napping Nibbles",
    "Peanut",
    "Tipsy Tootie",
    "Bad Axe",
    "Bear Claw",
    "Beary Wise",
    "Fury Knuckle",
    "Heavy Bear",
    "Pan Chucks",
    "Qi Bear",
    "Tough Teddy",
    "Calming Voice",
    "Guiding Light",
    "Holy Curselifter",
    "Iron Resolve",
    "Mighty Blade",
    "Radiant Horn",
    "Vibrant Glow",
    "Wise Shield",
    "Bullseye",
    "Hook",
    "Lookie Rookie",
    "Quick Draw",
    "Serious Grey",
    "Sharp Fox",
    "Wildshot",
    "Wily Red",
    "Kit Napper",
    "Meowzio",
    "Plundering Puma",
    "Shurikitty",
    "Silent Shadow",
    "Slippery Paws",
    "Sly Pickings",
    "Smooth Mimimeow",
    "Bun Bun",
    "Buttons",
    "Fluffy",
    "Hopper",
    "Snowball",
    "Spooky",
    "Whiskers",
    "Wiggles",
    "Bard Mask",
    "Decoy Doll",
    "Fighter Mask",
    "Guardian Mask",
    "Particularly Rusty Coin",
    "Particularly Rusty Coin",
    "Ranger Mask",
    "Really Big Ring",
    "Really Big Ring",
    "Thief Mask",
    "Wizard Mask",
    "Curse of the Snake's Eyes",
    "Curse of the Snake's Eyes",
    "Sealing Key",
    "Suspiciously Shiny Coin",
    "+1/-3 Modifier",
    "+1/-3 Modifier",
    "+1/-3 Modifier",
    "+1/-3 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+2/-2 Modifier",
    "+3/-1 Modifier",
    "+3/-1 Modifier",
    "+3/-1 Modifier",
    "+3/-1 Modifier",
    "+4 Modifier",
    "+4 Modifier",
    "+4 Modifier",
    "+4 Modifier",
    "-4 Modifier",
    "-4 Modifier",
    "-4 Modifier",
    "-4 Modifier",
    "Call to the Fallen",
    "Critical Boost",
    "Critical Boost",
    "Destructive Spell",
    "Destructive Spell",
    "Enchanted Spell",
    "Enchanted Spell",
    "Entangling Trap",
    "Entangling Trap",
    "Forced Exchange",
    "Forceful Winds",
    "Winds of Change",
    "Winds of Change",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge",
    "Challenge"
    ]
dsDeck = [ #Dragon Sorcerer Expansion card list
    "Dragalter",
    "Dystortivern",
    "Extraga",
    "Luut",
    "Mirroryu",
    "Oracon",
    "Renovern",
    "Shamanaga",
    "Smok",
    "Sorcerer Mask",
    "+6 DS Modifier",
    "-6 DS Modifier",
    "Egg of Fortune",
    "Sorcerer Challenge"
]
wadDeck = [ #Warriors and Druids Expansion card list
    "Big Buckley",
    "Buck Omens",
    "Doe Fallow",
    "Glowing Antler",
    "Maegisty",
    "Magus Moose",
    "Majestelk",
    "Stagguard",
    "Agile Dagger",
    "Blinding Blade",
    "Critical Fang",
    "Hardened Hunter",
    "Looting Lupo",
    "Silent Shield",
    "Tenacious Timber",
    "Wolfgang Pack",
    "Bottomless Bag",
    "Druid Mask",
    "Even Bigger Ring",
    "Temporal Hourglass",
    "Warrior Mask",
    "+1/-1 WaD Modifier",
    "+2/-1 WaD Modifier",
    "+4 WaD Modifier",
    "-4 WaD Modifier",
    "Cursed Glove",
    "Soul Tether",
    "Rapid Refresh",
    "Druid Challenge",
    "Warrior Challenge"
]
banDeck = [ #Berserkers and Necromancers Expansion card list
    "Bark Hexer",
    "Beholden Retriever",
    "Bone Collector",
    "Boston Terror",
    "Grim Pupper",
    "Hollow Husk",
    "Perfect Vessel",
    "Shadow Saint",
    "Annihilator",
    "Brawling Spirit",
    "Gruesome Gladiator",
    "Meowntain",
    "Rabid Beast",
    "Roaryal Guard",
    "Unbridled Fury",
    "Berserker Mask",
    "Biggest Ring Ever",
    "Goblet of Caffeination",
    "Necromancer Mask",
    "Silver Lining",
    "+2/-2 BaN Modifier",
    "+7 BaN Modifier",
    "Dragon's Bile",
    "Soulbound Grimoire",
    "Lightning Labrys",
    "Lightning Labrys",
    "Mass Sacrifice",
    "Mass Sacrifice",
    "Berserker Challenge",
    "Necromancer Challenge"
]
baqBanners = [ #Banner Quest Expansion list of banners
    "Bard Banner",
    "Berserker Banner",
    "Druid Banner",
    "Fighter Banner",
    "Guardian Banner",
    "Hunter's Trophy Banner",
    "Necromancer Banner",
    "Ranger Banner",
    "Thief Banner",
    "Warrior Banner",
    "Wizard Banner"
]
baqDeck = [ #Banner Quest Expansion card list
    "Bone Bruiser",
    "Crushing Crusader",
    "Deft Paw",
    "Grave Howl",
    "Loopy Lyricist",
    "Mystical Melody",
    "Shadow Striker",
    "Thorn Blade",
    "Ursine Protector",
    "Wild Hooves",
    "Prism Mask",
    "Prism Mask",
    "Prism Mask",
    "Chaos Mask",
    "Chaos Mask",
    "Morph Mask",
    "Morph Mask",
    "Morph Mask",
    "Relic Amp",
    "Relic Amp",
    "Synergy Boost",
    "Synergy Boost",
]
kseDeck = [ #Kickstarter Exclusive card list
    "Hamlet",
    "Bearserker",
    "Complex Illusion",
    "Enchantler",
    "Hoodwink",
    "Purring Bandit",
    "Nimble Gray",
    "Mimi",
    "Mysterious Feather",
    "Mask of Misfortune",
    "+1/-4 KSE Modifier",
    "+2/-3 KSE Modifier",
    "+3/-2 KSE Modifier",
    "+4/-1 KSE Modifier",
    "Captivating Spell",
    "Bard Challenge",
    "Fighter Challenge",
    "Guardian Challenge",
    "Ranger Challenge",
    "Thief Challenge",
    "Wizard Challenge"
]
limitedCardsDeck = [ #Cards from buying the vinyl figures
    "Howl of the Dead",
    "Reigning King"
]
htsDeck = [ #Here to Sleigh Expansion card list
    "Gift Bearer",
    "Santa Claws",
    "Christmas Carol",
    "Lil' Drummer Bard",
    "Shiny Nose",
    "Snow Slinger",
    "Prancer",
    "Shooting Star",
    "Fireplace Fugitive",
    "Gift Bag Bandit",
    "Evergreen",
    "Holly Jolly",
    "Freshly Sharpened Skates",
    "Milk and Cookies",
    "Garbage Gift Challenge",
    "Garbage Gift Challenge",
    "Garbage Gift Challenge",
    "Good Gift Challenge",
    "Good Gift Challenge",
    "Good Gift Challenge",
]
htsGifts = [ #Gifts from Here to Sleigh
    "Bag of Holding Gifts",
    "EZ Mix Potions",
    "Mythical Mystery",
    "Rudolph's Nose",
    "Snows of Time",
    "The Gift of Destruction",
    "Warm Socks",
    "Endless Unwrapping",
    "Gag Gift",
    "Lump of Coal",
    "Mint Condition Mittens",
    "Potluck Surprise",
    "Really Itchy Sweater",
    "Watchful Medallion",
    "White Elephant",
]
monsterDeck = [ #Base Game list of Monsters
    "Abyss Queen",
    "Anuran Cauldron",
    "Arctic Aries",
    "Bloodwing",
    "Corrupted Sabretooth",
    "Crowned Serpent",
    "Dark Dragon King",
    "Dracos",
    "Malamammoth",
    "Mega Slime",
    "Orthus",
    "Rex Major",
    "Terratuga",
    "Titan Wyvern",
    "Warworn Owlbear"
    ]
wadMonsterDeck = ["Feral Dragon","Muscipula Rex"]    #Monsters from Warriors and Druids
banMonsterDeck = ["Doombringer","Reptilian Ripper"] #Monsters from Berserkers and Necromancers
dsMonsterDeck = ["Calamity Mongrel"]                 #Monsters from Dragon Sorcerers
baqMonsterDeck = ["Chitin Scourge","Razor Tongue"]  #Monsters from Banner Quest
moeDeck = [ #Monster Expansion card list
    "Ancient Megashark",
    "Clawed Nightmare",
    "Dragon Wasp",
    "Goretelodont",
    "Lumbering Demon",
    "Possessed Plush",
    "Reef Ripper",
    "Saffyre Phoenix",
    "Scavenger Griffin",
    "Venomous Gemini",
    "Voltclaw Lion",
    "Wandering Behemoth",
    "Wicked Sea Serpent"
    ]

#How many images are downloaded and in the folders
# import glob
# globs = glob.iglob('**/[!4]*.png',
#                     root_dir='C:\\Users\\zsado\\Downloads\\htso\\src\\card_images',
#                     recursive=True, include_hidden=True)
# tempArray = list(globs)
# print(len(tempArray))