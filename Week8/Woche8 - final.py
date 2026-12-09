import json

FILENAME = "highscores.json"


class ScoreEntry:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def display(self):
        print(self.name, "-", self.score, "pts")


def save_scores(scores):
    data = []
    for entry in scores:
        data.append({"name": entry.name, "score": entry.score})

    with open(FILENAME, "w") as file:
        json.dump(data, file, indent=4)


def load_scores():
    try:
        with open(FILENAME, "r") as file:
            data = json.load(file)

        scores = []
        for item in data:
            scores.append(ScoreEntry(item["name"], item["score"]))
        return scores

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def show_top_5(scores):
    print("\n--- GLOBAL TOP 5 ---")
    sorted_scores = sorted(scores, key=lambda entry: entry.score, reverse=True)

    if not sorted_scores:
        print("No highscores saved yet.")
    else:
        for entry in sorted_scores[:5]:
            entry.display()


scores = load_scores()

while True:
    cmd = input("\nCommand (add / top5): ")

    if cmd == "add":
        name = input("Player name: ")
        try:
            points = int(input("Score: "))
            scores.append(ScoreEntry(name, points))
            save_scores(scores)
            print("Score saved to JSON!")
        except ValueError:
            print("Invalid score! Please enter a whole number.")
    elif cmd == "top5":
        show_top_5(scores)
    else:
        print("Unknown command!")