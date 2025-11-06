from core.player import Player
from game import Game


def play(player, monster):
    battle_continue = True
    if first_to_play(player.speed, monster.speed) == "monster":
        turn = 0
        monster.attack(player)
        if player.hp <= 0:
            battle_continue = False
            print(f"{monster.name} Win !!!!!!\n")
    else:
        turn = 1
        player.attack(monster)
        if monster.hp <= 0:
            battle_continue = False
            print(f"{player.name} Win !!!!!!\n")

    while battle_continue:
        if turn % 2 == 0:
            player.attack(monster)
            if monster.hp <= 0:
                battle_continue = False
                print(f"{player.name} Win !!!!!!\n")
        if turn % 2 == 1:
            monster.attack(player)
            if player.hp <= 0:
                battle_continue = False
                print(f"{monster.name} Win !!!!!!\n")
        turn += 1



def first_to_play(player_speed, monster_speed):
    player_value = Game.roll_dice(6) + player_speed
    monster_value = Game.roll_dice(6) + monster_speed
    if monster_value > player_value:
        return "monster"
    else:
        return "player"


def main():
    while True:
        if Game.start() == "battle":
            player = Player("aviel")
            monster = Game.choose_random_monster()
            play(player, monster)
        else:
            break

if __name__ == '__main__':
    main()
