from main import *
def fieldHero(index,game):
    if game.heroAbilityUsed[game.activePlayer][game.playerHeroes[game.activePlayer][index]]:
        game.activateHeroAbility(game.activePlayer,index)
    # if testingPhase:
    #     print(playerHeroes[activePlayer.current()][index], "ability activated.")
    # activateHeroAbility(index)
    return