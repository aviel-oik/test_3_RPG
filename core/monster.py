from  core.competitor import Competitor
import random


class Monster(Competitor):

    def __init__(self, name, hp, type, speed, power, armor_rating):
        super().__init__(name, hp, speed, power, armor_rating)
        self.type = type
        self.weapon = random.choice(["knife", "sword", "axe"])

    def speak(self):
        print(f"I am {self.name} the {self.type}")

