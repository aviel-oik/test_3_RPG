import random
# import game

class Competitor:

    def __init__(self, name, hp, speed, power, armor_rating):
        self.name = name
        self.hp = hp
        self.speed = speed
        self.power = power
        self.armor_rating = armor_rating

    def speak(self):
        pass

    def attack(self, rival):
        import game
        print(f"{self.name} attack")
        attack_value = game.Game.roll_dice(20) + self.speed
        if attack_value > rival.armor_rating:
            print("HIT \n")
            damage = game.Game.roll_dice(6) + self.power
            if not hasattr(self, "profession"):
                if self.weapon == "knife":
                    damage = damage * 0,5
                if self.weapon == "axe":
                    damage = damage * 1,5
            rival.hp = rival.hp - damage
            print(f"Damage : {damage}")
        else:
            print("MISS \n")












