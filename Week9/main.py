from states.menu import Menu
from states.playing import Playing
from states.game_over import GameOver

current_state = Menu()

while True:
    next_state = current_state.update()

    if next_state == "MENU":
        current_state = Menu()
    elif next_state == "PLAYING":
        current_state = Playing()
    elif next_state == "GAME_OVER":
        current_state = GameOver()