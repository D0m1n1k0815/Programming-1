class Menu:
    def update(self):
        print("\nYou are in the Menu.")
        choice = input("Type 'play' to start: ")
        if choice == "play":
            return "PLAYING"
        return None