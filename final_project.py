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

        if user_choice == "health potion":
            print("you drank the health potion and got more health(20%)")
            health = health * 1.20
            break
        elif user_choice == "mysterious bucket":
            confirm = input("are you sure you want to drink this")
            if confirm == "no":
                print("ok, choose between health potion and mysterious bucket again")
            elif confirm == "yes":
                print("you drank the mysterious bucket with liquid. now your health is {health}")
            break
        else :
            print("not one of the options, type yes or no")
    else :
        print("not one of the options, please type in health potion or mysterious bucket with liquid")
    visited_rooms.append("basement_bathroom")

    current_room = input("where do you want to go next(basement bedroom or basement vent)")
    return health, visited_rooms, current_room

def basement_bedroom (inventory, visited_rooms):
    has_key = "key" in inventory
    if basement_bedroom not in visited_rooms:
        print("you haven't checked the basement bedroom yet")
    while True:
        print("choose between the baseball bat, and the key")
        user_choice = input ("what do you want to do")

        if user_choice == "baseball bat":
            print("you choose the baseball bat (it does 35 dmg)")
            if "baseball bat" not in inventory:
                inventory.append("baseball bat")
        elif user_choice == "key":
            if "key" not in inventory:
                inventory.append("key")
        visited_rooms.append("basement_bedroom")
    current_room = input(("where do you want to go next (basement bathroom or basement vent"))
    return inventory, visited_rooms, current_room
def basement_vent(current_room):
    print("choose to turn left, or right")
    user_choice = input("what do you want to do")
    if user_choice == "left":
        current_room = "kitchen"
    elif user_choice == "right":
        current_room = "garage"
    return current_room

def kitchen_1 (inventory, health, shields, dmg, dog_ally, defeated_enemies, visited_rooms, combat_1):
    combat_1("guard", 40, 10, health, shields, dmg, dog_ally)
    if "kitchen" not in visited_rooms:
        print("you haven't checked the kitchen yet")
    while True:
        print("choose between the apple and the knife")
        user_choice = input("what do you want to do")
    if user_choice == "knife":
        if "baseball bat " in inventory:
            inventory.remove("baseball bat")
            inventory.append("knife")
    elif user_choice == "apple":
        health = health *1.15

    visited_rooms.append("kitchen_1")

    print("where do you want to go next(fridge, garage, or secondary bathroom)")
    current_room = input("what do you want to do")


    return inventory, health

def garage_1 (inventory, visited_rooms):
    if garage_1 not in visited_rooms:
        print("you haven't checked the garage yet.")
    while True:
        print("choose between excalibur and dog toy")
        user_choice = input("what do you want to do")
        if user_choice == "excalibur":
            print("you just got excalibur(best sword in the game btw)")
            break
    elif user_choice == "dog toy":
    print("you got the dog toy. you can tame the scary guard dog with this")