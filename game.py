import random
from core.orc import Orc
from core.goblin import Goblin

class Game:

    @classmethod
    def start(cls):
        print("welcome to the game !")
        return cls.show_menu()

    @classmethod
    def show_menu(cls):
        choice = input("choose one of the two options :\n 1- battle\n 2- exit\n")
        if choice == "1":
            return "battle"
        else: # if incorrect input exit
            return "exit"

    @classmethod
    def choose_random_monster(cls):
        choice = random.choice(["orc", "goblin"])
        if choice == "orc":
            return Orc("Bob_the_monster")
        else:
            return Goblin("Steve_the_monster")

    @classmethod
    def battle(cls, player, monster):
        pass

    @classmethod
    def roll_dice(cls, sides):
        value = random.randint(0,6)
        return value


