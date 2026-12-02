from collections import deque

class Ticket:
    def __init__(self, name):
        self.name = name
    def say_name(self):
        print(self.name)

ticket = deque()

while True:
    cmd = input("next || status: ")

    if cmd == "next":
        if ticket:
            curr = ticket.popleft().name
            print("Ticket", curr, "has been solved")
    elif cmd == "status":
        for i in ticket:
            i.say_name()
    else:
        ticket.append(Ticket(cmd))