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


def secondary_bathroom(current_room):
    print("you are currently in the secondary bathroom")
    while True:
        print("where do you want to go next(secondary_bedroom or kitchen_1)")
        current_room = input("what do you want to do")
        if current_room in ["secondary_bedroom", "kitchen_1"]:
            return current_room
        else:
            print("not vaild room enter secondary_bedroom or kitchen_1")

def basement_bathroom (health, visited_rooms):
    if "basement_bathroom" not in visited_rooms:
        print("you haven't checked the basement bathroom yet")

        while True:
            print("you are in the basement bathroom")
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
                    health = health - 25
                    print(f"you drank the mysterious bucket with liquid. now your health is {health}")
                    break
                else :
                    print("not one of the options, type yes or no")
            else :
                print("not one of the options, please type in health potion or mysterious bucket with liquid")


    visited_rooms.append("basement_bathroom")
    while True:
        current_room = input("where do you want to go next(basement_bedroom or basement_vent):")
        if current_room in ["basement_bedroom", "basement_vent"]:
            break
        print("not a vaild room, try again")
    return health, visited_rooms, current_room

def basement_bedroom (inventory, visited_rooms):
    has_key = "key" in inventory
    if "basement_bedroom" not in visited_rooms:
        while True:
            print("choose between the baseball bat, and the key")
            user_choice = input ("what do you want to do:")

            if user_choice == "baseball bat":
                print("you choose the baseball bat (it does 35 dmg)")
                if "baseball bat" not in inventory:
                    inventory.append("baseball bat")
                break
            elif user_choice == "key":
                if "key" not in inventory:
                    inventory.append("key")
                break
            else:
                print("not a vaild option, type in baseball bat or key")


    visited_rooms.append("basement_bedroom")
    current_room = input("where do you want to go next (basement_bathroom or basement_vent):")
    return inventory, visited_rooms, current_room


def basement_vent(current_room):
    while True:
        print("choose to turn left, or right")
        user_choice = input("what do you want to do:")
        if user_choice == "left":
            return "kitchen_1"
        elif user_choice == "right":
            return "garage_1"
        else:
            print("not a vaild option, enter left or right")

def kitchen_1 (inventory, health, shields, dmg, dog_ally, defeated_enemies, visited_rooms, combat_1):
    health, shields, defeated_enemies = combat_1("guard", 40, 10, health, shields, dmg, dog_ally, defeated_enemies, inventory, bonus_dmg)
    if health <= 0:
        return inventory, health, "game_over", shields

    
    if "kitchen_1" not in visited_rooms:
        print("you haven't checked the kitchen yet")

        while True:
            print("choose between the apple and the knife")
            user_choice = input("what do you want to do:")
            if user_choice == "knife":
                if "baseball bat" in inventory:
                    inventory.remove("baseball bat")
                    print("you swapped your baseball bat for the knife")
                inventory.append("knife")
                break
            elif user_choice == "apple":
                health = health *1.15
                break
            else:
                print("not a valid option. enter apple or knife")

    visited_rooms.append("kitchen_1")
    print("where do you want to go next(fridge_1, garage_1, or secondary_bathroom)")
    current_room = input("what do you want to do:")
    return inventory, health, current_room, shields


def garage_1(inventory, visited_rooms):
    if "garage_1" not in visited_rooms:
        print("you haven't checked the garage yet.")

    while True:
        print("choose between excalibur and the dog toy")
        user_choice = input("what do you want to do")
        if user_choice == "excalibur":
            if "baseball bat" in inventory:
                inventory.remove("baseball bat")
                print("your baseball bat got swapped out for excalibur")
            elif "knife" in inventory:
                inventory.remove("knife")
                print("your knife got swapped out for excalibur")
            else:
                print("you just got the excalibur(best weapon in the game btw)")
            inventory.append("excalibur")
            break
        elif user_choice == "dog toy":
            inventory.append("dog toy")
            print("you got the dog toy.(you can use this to tame a dog)")
            break
        else:
            print("not a valid option, enter excalibur or dog toy")

    visited_rooms.append("garage_1")
    print("where do you want to go next(kitchen_1 or secondary_bathroom)")
    current_room = input("what do you want to do:")

    return inventory, visited_rooms, current_room

def fridge_1 (health, shields, visited_rooms):
    if "fridge_1" not in visited_rooms:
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
            else:
                print("not one of the options, type yes or no")
        elif user_choice == "expired milk":
            confirm = input("are you sure you want to drink this:")
            if confirm == "no":
                print("ok choose between bottles of blue juice and expired milk")
            elif confirm == "yes":
                health = health - 20
                print(f"you drank the expired milk and got food posioning. now your health is {health}")
                break
            else :
                print("not one of the options, type yes or no")
        else:
            print("not one of the options, type blue juice or expired milk")

    visited_rooms.append("fridge_1")
    current_room = input("where do you want to go next(kitchen_1 or secondary_bedroom):")
    return health, shields, visited_rooms, current_room


def secondary_bedroom (inventory, bonus_dmg, visited_rooms):
    if "secondary_bedroom" not in visited_rooms:
        print("you haven't checked the secondary bedroom yet")
    while True:
        print("choose between the window(escapse route) and the tape")
        user_choice = input("what do you want to do (you could just escaspe the kidnapper house right now... and leave your friend behind to die):")
        if user_choice == "window":
            print("wow. you just escaped the kidnapper hosue, your free. but you will never see your friend again...")
            visited_rooms.append("secondary_bedroom")
            current_room = "escaped_ending"
            return inventory, bonus_dmg, visited_rooms, current_room
        elif user_choice == "tape":
            if "baseball bat" in inventory:
                bonus_dmg = bonus_dmg + 0.05
                print("you picked up the tape, sealed the window, and  wrapped it round your baseball bat for better grip. dmg buff by 5%.")
            else:
                print("you picked up the tape, sealed the window, but you have no baseball bat to get a dmg buff")
            break
        
        else:
            print("not a valid option enter window or tape")

    visited_rooms.append("secondary_bedroom")
    print("where do you want to go next(secondary_bathroom or attic_final)")
    current_room = input("what do you want to do:")
    return inventory, bonus_dmg, visited_rooms, current_room


def attic_final (inventory, bonus_dmg, dog_ally, health, shields, dmg, defeated_enemies):
    if "attic_final" not in visited_rooms:
        print("you haven't checked the attic yet")
    while True:
        print("do you want to tame the dog and get an ally during the final boss fight (dog toy required), or do you want to kill the dog for a fighting buff")
        user_choice = input("what do you want to do:")
        if user_choice == "tame dog":
            if "dog toy" in inventory:
                dog_ally = True
                print("you tamed the dog. he will attack every other time you attack. (he also does 20% dmg)")
                break
            else:
                print("you dont have the dog toy... you have to kill the dog")
        elif user_choice == "kill the dog":
            confirm = input("are you sure you want to kill the dog:")
            if confirm == "no":
                print("ok, choose between taming the dog or killing it")
            elif confirm == "yes":
                print("you killed the dog and got a 5% dmg buff")
                bonus_dmg = bonus_dmg + 0.05
                break
            else:
                print("not a valid option enter tame dog or kill the dog")
        else:
                print("not a valid option, enter tame dog or kill dog")



    print("the kidnapper shows up with your friend!!!")
    health, shields, defeated_enemies = combat_1("kidnapper",150,15, health, shields, dmg, dog_ally, defeated_enemies, inventory, bonus_dmg)
    if health > 0:
        current_room = "win_ending"
    else:
        current_room = "game_over"
    return health, current_room

def combat_1 (enemy_name, enemy_health, enemy_damage, health, shields, dmg, dog_ally, defeated_enemies=None, inventory=None, bonus_dmg=0):
    if defeated_enemies is None:
        defeated_enemies = []
    if inventory is None:
        inventory = []

    if enemy_name in defeated_enemies:
        print("you killed the enemy")
        return health, shields, defeated_enemies

    attack_counting = 0
    while enemy_health > 0 and health > 0:
        user_choice = input("do you want to attack or defend:")
        if user_choice == "attack":
            attack_counting += 1
            weapon_choice = input("what weapon do you want to use(fists, knife, baseball bat, excalibur):")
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

            total_dmg = dmg * (1 + bonus_dmg) 
            enemy_health -= total_dmg
            print(f"you attacked for {total_dmg} damage")


            if dog_ally and attack_counting % 2 == 0 and enemy_health > 0:
                enemy_health -= 20
                print("the dog bites the kidnapper(20 dmg dealt)")

        elif user_choice == "defend":
            print("you shield yourself from the kidnappers hit")
        else:
            print("not a vaild option. type attack, or defend")
            continue

        if enemy_health <= 0:
            print(f"you defeated the {enemy_name}")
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

def reset_game():
    global defeated_enemies, inventory, visited_rooms, health, shields, bonus_dmg, dog_ally, game_running, current_room
    defeated_enemies = []
    inventory = []
    visited_rooms = []
    health = 70
    shields = 50
    bonus_dmg = 0
    dog_ally = False
    game_running = True
    current_room = "basement_bedroom"

print("you are stuck inside a kidnappers basement. you have to save your friend from the kidnapper to escape and win")

while game_running:
    if current_room == "basement_bathroom":
        health, visited_rooms, current_room = basement_bathroom(health, visited_rooms)
    elif current_room == "basement_bedroom":
        inventory, visited_rooms, current_room = basement_bedroom(inventory, visited_rooms)
    elif current_room == "basement_vent":
        current_room = basement_vent(current_room)
    elif current_room == "kitchen_1":
        inventory, health, current_room, shields = kitchen_1(inventory, health, shields, dmg, dog_ally, defeated_enemies, visited_rooms, combat_1)
    elif current_room == "garage_1":
        inventory, visited_rooms, current_room = garage_1(inventory, visited_rooms)
    elif current_room == "fridge_1":
       health, shields, visited_rooms, current_room = fridge_1(health, shields, visited_rooms)
    elif current_room == "secondary_bedroom":
        inventory, bonus_dmg, visited_rooms, current_room = secondary_bedroom(inventory, bonus_dmg, visited_rooms)
    elif current_room == "secondary_bathroom":
        current_room = secondary_bathroom(current_room)
    elif current_room == "attic_final":
        health, current_room = attic_final(inventory, bonus_dmg, dog_ally, health, shields, dmg, defeated_enemies)
    elif current_room == "game_over":
        pass
    else:
        print(f"unknown room{current_room}")

    if health <= 0:
        replay = input("your journey has come to an end... do you want to try and save your friend agian (yes or no)?")
        if replay == "yes":
            reset_game()
        else:
            game_running = False
            break

    if current_room in ["escaped_ending" , "win_ending"]:
        if current_room == "win_ending":
            print("you defeated the kidnapper and saved your friend. good job.")
        replay = input("do you want to play again(yes or no)?")
        if replay == "yes":
            reset_game()
        else:
            game_running = False
            break