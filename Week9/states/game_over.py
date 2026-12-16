class GameOver:
    def update(self):
        print("\nYou are Game Over.")
        choice = input("Type 'menu' to go back: ")
        if choice == "menu":
            return "MENU"
        return None