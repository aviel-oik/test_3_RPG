from core.competitor import Competitor
import random


class Player(Competitor):

    def __init__(self, name):
        self.profession = random.choice(["Warrior", "Healer"])
        hp = 50
        if self.profession == "Healer":
            hp += 10
        speed = random.randint(5,10)
        power = random.randint(5,10)
        if self.profession == "Warrior":
            power += 2
        armor_rating = random.randint(5,15)
        super().__init__(name, hp, speed, power, armor_rating)

    def speak(self):
          print(f"I am {self.name}")

