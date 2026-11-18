import time

class Robot:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
        print("Robot", self.name, "took", amount, "damage. HP left:", self.hp)

robot_1 = Robot("Alpha", 100)
robot_2 = Robot("Beta", 80)

print("Starting Simulation...")
print("-" * 30)

while robot_1.hp > 0 and robot_2.hp > 0:
    robot_1.take_damage(15)
    robot_2.take_damage(10)
    
    print("-" * 30)
    time.sleep(1)

print("Simulation finished.")