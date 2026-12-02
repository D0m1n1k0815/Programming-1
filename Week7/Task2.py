class Action:
    def __init__(self, name):
        self.name = name
    def say_name(self):
        print(self.name)

history = []

while True:
    cmd = input("Action: ")

    if cmd == "undo":
        if history:
            inp = history.pop().name
            print(inp, "has been undone")
    elif cmd == "history":
        for i in history:
            i.say_name()
    else:
        history.append(Action(cmd))
        print(cmd, "has been added")