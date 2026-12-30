import main
lazy import secrets
def createCode() -> str:
    token = secrets.token_urlsafe(8)
    return token

def createGame(token: str, playerCount: int = 2):
    #This needs to do some stuff to run multiple games at the same time. Not doing that
    return