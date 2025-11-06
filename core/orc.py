from core.monster import Monster
import random

class Orc(Monster):

    def __init__(self, name):
        speed = random.randint(0,5)
        power = random.randint(10,15)
        armor_rating = random.randint(2,8)
        super().__init__(name, 50, "orc", speed, power,armor_rating)