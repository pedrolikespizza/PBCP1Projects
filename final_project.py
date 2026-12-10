# pb period 1 testing phase

import random

health = 70
shields = 50
dmg = 10
bonus_dmg = 0
inventory = []
visited_rooms = []
defeated_enemies = []
dog_ally = False
current_room = "basement_bedroom"
game_running = True




def basement_bathroom (health, visited_rooms):
    if basement_bathroom not in visited_rooms:
        print("you haven't checked the basement bathroom yet")
    while True:
        print("choose between the mysterious bucket with liquid, or get the health potion.")
        user_choice = input ("what do you want to do")

        if user_choice == "health_potion":
            print("you drank the health potion and got more health(20%)")
            health = health * 1.20
            break
        elif user_choice == "mysterious_bucket":
            confirm = input("are you sure you want to drink this")
            if confirm == "no":
                print("ok")
                