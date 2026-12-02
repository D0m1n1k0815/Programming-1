class Node:
    def __init__(self, text):
        self.text = text
        self.child1 = None
        self.child2 = None
        self.child3 = None


head = Node(
    "Hannes: 'I lost three items! Which one will you get?'\n"
    "1: Get the gold ring\n"
    "2: Get the honey jar\n"
    "3: Get the blueprint"
)

ring = Node(
    "A magpie has the ring on a branch. What do you do?\n"
    "1: Clap and shout\n"
    "2: Offer a shiny button\n"
    "3: Throw a stick"
)

honey = Node(
    "A hungry badger growls at the jar. What do you do?\n"
    "1: Toss dried fish\n"
    "2: Grab the jar fast\n"
    "3: Roar loudly"
)

plan = Node(
    "The parchment is wet in the creek. How do you dry it?\n"
    "1: Dry near a torch\n"
    "2: Put on a sunny rock\n"
    "3: Wring the water out"
)

head.child1 = ring
head.child2 = honey
head.child3 = plan

ring.child1 = Node("Failed! The magpie flies away with the ring.")
ring.child2 = Node("Success! The magpie trades for the button.")
ring.child3 = Node("Almost! It drops in the mud, scratched.")

honey.child1 = Node("Success! The badger eats the fish, you take the jar.")
honey.child2 = Node("Failed! The badger snaps and the jar breaks.")
honey.child3 = Node("Almost! The badger flees, half the honey spills.")

plan.child1 = Node("Failed! The parchment catches fire.")
plan.child2 = Node("Success! It dries cleanly in the sun.")
plan.child3 = Node("Almost! The paper tears in half.")

current = head

while current.child1 is not None:
    print("\n" + current.text)
    answer = input("Choice (1-3): ")

    if answer == "1":
        current = current.child1
    elif answer == "2":
        current = current.child2
    elif answer == "3":
        current = current.child3

print("\n" + current.text)