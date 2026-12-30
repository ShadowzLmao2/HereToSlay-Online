# HereToSlay-Online
How to install on your system and how to make it work:
Make sure you have Python and pip downloaded. Run the commands  
`python --version`  
`pip --version`  
If you have an older version of Python, you can update it by running the Python install manager and launching it.
If you have an older version of Pip, run `python -m pip install --upgrade pip`. You can try using `py` or `python3` instead of `python` if that doesn't work.  
and if both return a version number, then you are good. If not, install Python from the official website or from the Microsoft Store. Then, install pip by clicking on this link and running the file: https://bootstrap.pypa.io/pip/pip.pyz  
 
Once that's done, you need to install Pygame. Run `pip install pygame` or `pip install pygame-ce` if that doesn't work.  
If you already have it downloaded, you can run `pip install pygame --upgrade` to update it instead. Use `pip install pygame-ce -- upgrade` if you used -ce when you installed.  
You'll need to repeat the same process for pygame_gui, so you can run `pip install pygame_gui` or `pip install pygame_gui --upgrade` in your terminal.  
For the image stuff, run `python3 -m pip install Pillow`, and if you already have Pillow installed, run `python3 -m pip install --upgrade Pillow`  

To get Cython working, run `pip install Cython` - it also works with a lowercase 'c'
You can instead update Taichi by running `pip install --upgrade Cython`
In the windows search bar, search "Use developer features", and under terminal, make sure "Enable sudo" is on.  
  
If you are working on the code, run `pip install pympler` because it is used to track memory usage.

To run the game, go into terminal (or a python terminal or any IDE if that works for you) and run draw.py (go into the src folder with the cd command and type `python run.py`)  
  
An online port of Here to Slay by UnstableGames. Go to https://unstablegames.com/collections/here-to-slay to purchase the original game. This port aims to include customizable decks per person with a ranked gamemode and the standard game with all Expansions selectable. It also includes all Expansions and Kickstarter cards. 1v1 and 2v2 ranked modes will be made available. FFA and 2v2 quickplays will also be made.  
Check out https://gamefound.com/en/projects/unstable-games/here-to-slay-dungeons/playnow?ref=creator_update to try out Here To Slay DUNGEONS online.  
Chances of each roll  
2  : 1/36  | 2.78%  
3  : 2/36  | 5.56%  
4  : 3/36  | 8.33%  
5  : 4/36  | 11.11%  
6  : 5/36  | 13.89%  
7  : 6/36  | 16.67%  
8  : 5/36  | 13.89%  
9  : 4/36  | 11.11%  
10 : 3/36  | 8.33%  
11 : 2/36  | 5.56%  
12 : 1/36  | 2.78%  

  
2+ : 36/36 | 100%  
3+ : 35/36 | 97.22%  
4+ : 33/36 | 91.67%  
5+ : 30/36 | 83.33%  
6+ : 26/36 | 72.22%  
7+ : 21/36 | 58.33%  
8+ : 15/36 | 41.67%  
9+ : 10/36 | 27.78%  
10+: 6/36  | 16.67%  
11+: 3/36  | 8.33%  
12+: 1/36  | 2.78%  
  
12-: 36/36 | 100%  
11-: 35/36 | 97.22%  
10-: 33/36 | 91.67%  
9- : 30/36 | 83.33%  
8- : 25/36 | 72.22%  
7- : 19/36 | 58.33%  
6- : 14/36 | 41.67%  
5- : 10/36 | 27.78%  
4- : 6/36  | 16.67%  
3- : 3/36  | 8.33%  
2- : 1/36  | 2.78%    
  
Todo:
- Tutorial
- GUI - Pygame stuff
- Internet Connection and p2p
- Fix images (higher res) for all of Here to Sleigh
- Banner Quest hero abilities (why, just why, does it have to be like that)
- Create tests required to pass before PRing
- Not much point implementing Sleigh gamemode, but it is on the list
- Implement BQ rules and BQ cards
- Check if the src/ in the images is necessary (src/cards.py)

Potential Optimizations:
- LRU Cache: I don't think I call any functions repeatedly, so not much point there.
- __slots__: reduces the amount of memory used up by classes. Already implemented for game()
- List Comprehension: I don't fully understand how this works
- Generators: Increment loops one at a time for huge memory savings

Notes:
- "Tokens" are used to tell what class a hero/leader is currently on a hero/leader that can change their class.
- When Banner Quest is enabled, the game cannot be won by having 5/7 heroes of different classes. Only by slaying 3 monsters or having 3 banners
- When Here to Sleigh is enabled, the game cannot be won by having 5/7 heroes of different classes. Only by slaying 3 monsters or having 3 good gifts
- When winning a challenge, you can Regift or Exchange a gift

Specific Ruling Clarified by Staff: 
- Leader abilities are all optional  
- Terratuga + Corrupted Sabretooth has the effect of the Hero not being destroyed and not stolen  
- Saffyre Phoenix can activate on the opponent's turn and you can use the roll effect  
- All effects in the End Phase activate in the order the player chooses  
- There is no limit to party size  
- Items can be played on other players' heroes  
- Items go with Heroes (ie. if stolen, the item is stolen too)  
- Boston Terror can be used on a player with no cards in hand  
- *Bard banner shouldn't let you use a hero effect you already activated (not 100% certain answer)

1v1 Casual Rules:
Leader Bans: The Shadow Claw

2v2 Official Variant:
- Win by Slaying 5 Monsters or collecting 10 Heroes (No class requirement)
- Take turns, assuming sides are blue and orange, the turn order is; blue 1, orange 1, blue 2, orange 2
- Teammates can share hand knowledge but cannot share cards
- Monster attack requirements require both players to have enough Heroes and their teammate must agree to attack.
- Leaders do not count towards attacking Hero class requirements
- Max 5 Heroes in a party, discard a Hero if you have 5 and are trying to play another
Item Bans: All Masks
Monster Bans: Mega Slime, Wandering Behemoth, Saffyre Phoenix, Venomous Gemini


Ranked Rules:
- 2 Players
- No Banners
- Each player gets a unique deck
- Max 7 Heroes in a party
    - Trading Heroes happens reglardless of how many Heroes you have in your party, stealing fails if you have 7
- First to 4 Monsters or 7 unique Heroes (plus the leader being a different type) wins
- Leader Bans: The Shadow Claw
- Hero Bans: Dystortivern, Dodgy Dealer, Grim Terror
- Monster Bans: Venomous Gemini, Clawed Gemini
- Other Bans:
    - All of 'Here to Sleigh'

Considering Banning: Mass Sacrifice, Captivating Spell, Even Bigger Ring, Mega Slime, Doombringer, Anuran Cauldron, Lucky Bucky, Vicious Wildcat

Wiki: https://www.unstablegameswiki.com/index.php?title=Here_To_Slay

Fun details:
Even Bigger Ring gives up to a 55.6% chance higher than without to succeed. (from 8+ or 9+)


Questions:
Does Maegisty's effect return Items to the hand too?
Does the +4 Warriors and Druids modifier let you draw after the modifier is played or after all modifiers are played