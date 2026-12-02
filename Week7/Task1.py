class Item:
    def __init__(self, name):
        self.name = name
    def say_name(self):
        print(self.name)

inv = []

while True:
    cmd = input("add || show: ")

    if cmd == "add":
        cmd = input("what Item? ")
        inv.append(Item(cmd))
    elif cmd == "show":
        for i in inv:
            i.say_name()
    else: print("wrong Input")