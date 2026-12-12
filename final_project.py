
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

def basement_bedroom():
    global current_room
    print("you are in the basement bedroom")
    choice_1 = input("what do you want to do(go to basement bathroom or basement vent)")

    if choice_1 == "go to bathroom":
        current_room = "basement_bathroom"
    elif choice_1 == "go to vent":
        current_room = "basement_vent"
    else:
        print("not vaild input. input go to bathroom or go to vent")
def basement_bathroom():
    global current_room
    print("you are in the basement bathroom")
    choice_2 = input("what do you want to ")
def basement_vent():
    print("you are in the basement vent")

def kitchen_1():
    print("you are in the kitchen")

def garage_1():
    print("you are in the garage")

def fridge_1():
    print("you are at the fridge")

def secondary_bedroom():
    print("you are in the secondary bedroom")

def secondary_bathroom():
    print("you are in the secondary bathroom")

def attic_final():
    print("you are in the attic")



def basement_bathroom (health, visited_rooms):
    if basement_bathroom not in visited_rooms:
        print("you haven't checked the basement bathroom yet")
    while True:
        print("choose between the mysterious bucket with liquid, or get the health potion.")
        user_choice = input ("what do you want to do:")

        if user_choice == "health potion":
            print("you drank the health potion and got more health(20%)")
            health = health * 1.20
            break
        elif user_choice == "mysterious bucket":
            confirm = input("are you sure you want to drink this:")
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

    current_room = input("where do you want to go next(basement bedroom or basement vent):")
    return health, visited_rooms, current_room

def basement_bedroom (inventory, visited_rooms):
    has_key = "key" in inventory
    if basement_bedroom not in visited_rooms:
        print("you haven't checked the basement bedroom yet")
    while True:
        print("choose between the baseball bat, and the key")
        user_choice = input ("what do you want to do:")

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
    user_choice = input("what do you want to do:")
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
        user_choice = input("what do you want to do:")
    if user_choice == "knife":
        if "baseball bat " in inventory:
            inventory.remove("baseball bat")
            print("you swapped your baseball bat for the knife")
            inventory.append("knife")
    elif user_choice == "apple":
        health = health *1.15

    visited_rooms.append("kitchen_1")

    print("where do you want to go next(fridge, garage, or secondary bathroom)")
    current_room = input("what do you want to do:")


    return inventory, health

def garage_1 (inventory, visited_rooms):
    if garage_1 not in visited_rooms:
        print("you haven't checked the garage yet.")
        user_choice = input("what do you want to do")
        if user_choice == "excalibur":
            if "baseball bat " in inventory:
                inventory.remove("baseball bat")
                print("your baseball bat got swapped out for excalibur")
            elif "knife" in inventory:
                inventory.remove("knife")
                print("your knife got swapped out for excalibur")
            else:
                print("you just got the excalibur(best weapon in the game btw)")
            inventory.append("excalibur")
        elif user_choice == "dog toy":
            inventory.append("dog toy")
            print("you got the dog toy.(you can use this to tame a dog)")

        visited_rooms.append("garage_1")

        print("where do you want to go next(kitchen or secondary bathroom)")
        current_room = input("what do you want to do:")

    return inventory, visited_rooms, current_room

def fridge_1 (health, shields, visited_rooms):
    if fridge_1 not in visited_rooms:
        print("you haven't checked the fridge yet")
    while True:
        print("choose between bottles of blue juice and expired milk")
        user_choice = input("what do you want to do:")

        if user_choice == "blue juice":
            confirm = input("are you sure you want to drink this:")
            if confirm == "no":
                print("ok choose between bottles of blue juice and expired milk")
            elif confirm == "yes":
                print("you drank the bottles of blue juice and got more shields(25% each)")
                shields = shields * 1.50
                break
            elif user_choice == "expired milk":
                confirm = input("are you sure you want to drink this:")
                if confirm == "no":
                    print("ok choose between bottles of blue juice and expired milk")
                elif confirm == "yes":
                    print("you drank the expired milk and got food posioning. now your health is {health}")
                break
            else :
                print("not one of the options, type yes or no")
        else:
            print("not one of the options, type blue juice or expired milk")

        visited_rooms.append("fridge_1")

        current_room = input("where do you want to go next(kitchen or secondary bedroom):")

    return health, shields, visited_rooms, current_room

def secondary_bedroom (inventory, bonus_dmg, visited_rooms):
    if secondary_bedroom not in visited_rooms:
        print("you haven't checked the secondary bedroom yet")
    while True:
        print("choose between the window(escapse route) and the tape")
        user_choice = input("what do you want to do (you could just escaspe the kidnapper house right now... and leave your friend behind to die):")
        if user_choice == "window":
            print("wow. you just escaped the kidnapper hosue, your free. but you will never see your friend again...")
            visited_rooms.append("secondary_bedroom")
            current_room = "escape_hosue_ending"
            return inventory, bonus_dmg, visited_rooms
        elif user_choice == "tape":
            if "baseball bat" in inventory:
                bonus_dmg = bonus_dmg + 0.05
                print("you picked up the tape, sealed the window, and  wrapped it round your baseball bat for better grip. dmg buff by 5%.")
            else:
                print("you picked up the tape, sealed the window, but you have no baseball bat to get a dmg buff")
        visited_rooms.append

        ("secondary_bedroom")
        print("where do you want to go next(secondary bathroom or attic)")
current_room = input("what do you want to do:")

def attic_final (inventory, bonus_dmg, dog_ally, health, shields, dmg, defeated_enemies):
    if attic_final not in visited_rooms:
        print("you haven't checked the attic yet")
    while True:
        print("do you want to tame the dog and get an ally during the final boss fight (dog toy required), or do you want to kill the dog for a fighting buff")
        user_choice = input("what do you want to do:")
        if user_choice == "tame dog":
            print("you tamed the dog. he will attack every other time you attack. (he also does 20% dmg)")
        elif user_choice == "kill the dog":
            confirm = input("are you sure you want to kill the dog:")
            if confirm == "no":
                print("ok, choose between taming the dog or killing it")
                user_choice = input("what do you want to do:")
            elif confirm == "yes":
                print("you killed the dog and got a 5% dmg buff")
                bonus_dmg = bonus_dmg + 0.05
                print("the kidnapper shows up with your friend!!!")

def combat_1 (enemy_name, enemy_health, enemy_damage, health, shields, damage, dog_ally, defeated_enemies = None, inventory = None, bonus_dmg = 0):
    if defeated_enemies is None:
        defeated_enemies = []
    if inventory is None:
        inventory = []

def reset_game():
    global defeated_enemies, inventory, health, shields, game_running, current_room, enemy_health, enemy_damage
    defeated_enemies = []
    inventory = []
    health = 70
    shields = 50
    game_running = True
    current_room = "basement_bathroom"


    if enemy_name in defeated_enemies:
        print("you killed the enemy")
        return health, shields, defeated_enemies


    attack_counting = 0

    while enemy_health > 0 and health > 0:
        user_choice = ("do you want to attack or defend")
        if user_choice == "attack":
            attack_counting += 1
            weapon_choice = ("what weapon do you want to use(fists, knife, baseball bat, excalibur)")
            if weapon_choice == "excalibur" and "excalibur" in inventory:
                dmg = 45
                print("you attacked the kidnapper with excalibur ")
            elif weapon_choice == "baseball bat" and "baseball bat" in inventory:
                dmg = 35
                print("you attacked the kidnapper with baseball bat ")
            elif weapon_choice == "knife" and "knife" in inventory:
                dmg = 25
                print("you attack the kidnapper with knife ")
            else:
                dmg = 10
                print("you attacked the kidnapper with your... hands?")

            total_dmg = dmg + bonus_dmg 
            enemy_name -= total_dmg
            print(f"you attacked for {total_dmg} damage")

            return health, shields, defeated_enemies

            if dog_ally and attack_counting % 2 == 0:
                enemy_health -= 20
                print("the dog bites the kidnapper(20 dmg dealt)")

        elif user_choice == "defend":
            print("you shield yourself from the kidnappers hit")
        else:
            print("not a vaild option. type attack, or defend")


        if enemy_health <= 0:
            print(f"you defeated the{enemy_name}")
            defeated_enemies.append(enemy_name)
            break


        incoming_damage = enemy_damage
        if user_choice == "defend":
            incoming_damage /= 2
        if shields > 0:
            shields -= incoming_damage
            if shields < 0:
                health += shields
                shields = 0
            else:
                health -= incoming_damage
            if health <= 0:
                print("you lost all of your health... and died")
                break

            return health, shields, defeated_enemies


while game_running:
    if current_room == "basement_bathroom":
        basement_bathroom()
    elif current_room == "basement_bedroom":
        basement_bedroom()
    elif current_room == "basement_vent":
        basement_vent()
    elif current_room == "kitchen_1":
        kitchen_1()
    elif current_room == "garage_1":
        garage_1
    elif current_room == "fridge_1":
        fridge_1
    elif current_room == "secondary_bedroom":
        secondary_bedroom
    elif current_room == "secondary_bathroom":
        secondary_bathroom
    elif current_room == "attic_final":
        attic_final

    if health <= 0:
        replay = input("your journey has come to an end... do you want to try and save your friend agian (yes or no)?")

        if replay == "yes":
            reset_game()
    else:
        game_running = False
        break

    if current_room in ["escaped_ending" , "win_ending"]:
        replay = input("you defeated the kidnapper and saved your friend good job. do you want to play again (yes or no)?")
        if replay == "yes":
            reset_game()
        else:
            game_running = False
            break