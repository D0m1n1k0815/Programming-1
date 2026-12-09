import json

FILENAME = "highscores.json"


# TODO 1: Create the ScoreEntry class with self.name, self.score, and display(self)
class ScoreEntry:
    pass


# TODO 2: Convert all ScoreEntry objects into dictionaries and save them to FILENAME using json.dump()
def save_scores(scores):
    pass


# TODO 3: Load the JSON file (handle FileNotFoundError & json.JSONDecodeError with try/except)
#         and convert each dictionary back into a ScoreEntry object
def load_scores():
    return []


# TODO 4: Sort scores from highest to lowest and print the top 5 entries
def show_top_5(scores):
    pass


scores = load_scores()

# TODO 5: Build the interactive loop for "add" (with try/except ValueError for the score) and "top5"
while True:
    cmd = input("\nCommand (add / top5): ")