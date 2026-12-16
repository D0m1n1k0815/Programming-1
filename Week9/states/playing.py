class Playing:
    def update(self):
        print("\nYou are playing.")
        choice = input("Type 'menu' or 'die': ")
        if choice == "menu":
            return "MENU"
        elif choice == "die":
            return "GAME_OVER"
        return None