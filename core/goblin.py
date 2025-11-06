from core.monster import Monster
import random

class Goblin(Monster):

    def __init__(self,name):
        speed = random.randint(5,10)
        power = random.randint(5,10)
        super().__init__(name, 20, "goblin", speed, power, 1)