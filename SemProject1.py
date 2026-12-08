#Name:
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3,
        "Damage mean" : "5 - 15",
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
        "Damage mean" : "4 - 9",
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
        "Damage mean": "2 - 20",
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
        "Damage mean": "6 - 18",
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2,
        "Damage mean": "3 - 8",
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3,
        "Damage mean": "4 - 15",
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4,
        "Damage mean": "6 - 16",
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4,
        "Damage mean": "6 - 24",
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4,
        "Damage mean": "7 - 32",
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.

#Variables

D20 = 1
Turn = 1
Fight = False
DiceCharge = 0

print("In this game prototype, you pick option by saying numbers, like 1, 2 etc. the fist option you can pick with 1.")
time.sleep(1.5)

Hidden = int(input("Press one to start:"))

Hero = int(input("Who do you want to be? (Laezel, Shadowhear, Gale, Astarion) :"))
if Hero == 1:
    Hero = "Laezel"
elif Hero == 2:
    Hero = "Shadowheart"
elif Hero == 3:
    Hero = "Gale"
else:
    Hero = "Astarion"

time.sleep(0.5)

Enemy = int(input("Who do you want to fight? (Goblin, Orc, Troll, Mindflayer, Dragon) :"))
if Enemy == 1:
    Enemy = "Goblin"
elif Enemy == 2:
    Enemy = "Orc"
elif Enemy == 3:
    Enemy = "Troll"
elif Enemy == 4:
    Enemy = "Mindflayer"
else:
    Enemy = "Dragon"

time.sleep(0.7)

print(f"{Hero} rolls the dice. . .")
D20 = random.randint(1, 20)
Heroinitiative = D20 + (partyDict[Hero]["Init"])
time.sleep(0.7)
print(f"{Hero} Initiative is {Heroinitiative}!")

print(f"{Enemy} rolls the dice. . .")
D20 = random.randint(1, 20)
Enemyinitiative = D20 + (partyDict[Hero]["Init"])
time.sleep(0.7)
print(f"{Enemy} Initiative is {Enemyinitiative}!")
time.sleep(0.7)

if Heroinitiative >= Enemyinitiative:
    print(f"{Hero} goes first.")
    Turn = 1
else:
    print(f"{Enemy} goes first.")
    Turn = 2

time.sleep(0.5)
HP = partyDict[Hero]["HP"]
EHP = enemyDict[Enemy]["HP"]
Fight = True

while Fight == True:

    if Turn == 1:
        print(f"HP:{EHP}" , "AC:" + str(enemyDict[str(Enemy)]["AC"]), "AtkMod:" + str(enemyDict[str(Enemy)]["AtkMod"]) , "Damage range:" + str(enemyDict[str(Enemy)]["Damage mean"]))
        print()
        print(f"HP:{HP}", "AC:" + str(partyDict[str(Hero)]["AC"]), "AtkMod:" + str(partyDict[str(Hero)]["AtkMod"]) , "Damage range:" + str(partyDict[str(Hero)]["Damage mean"]))
        print()
        print("Attack: Basic attack. (1)")
        Move = int(input("Choose a move:"))
        time.sleep(0.5)

        if Hero == "Laezel":
            partyDict[Hero].update({"Damage": random.randint(1,6) + random.randint(1,6) + 3})
        elif Hero == "SHadowhear":
            partyDict[Hero].update({"Damage": random.randint(1,6) + 3})
        elif Hero == "Gale":
            partyDict[Hero].update({"Damage": random.randint(1,10) + random.randint(1,10)})
        else:
            partyDict[Hero].update({"Damage": random.randint(1,8) + random.randint(1,6) + 4})

        if Enemy == "Goblin":
            enemyDict[Enemy].update({"Damage": random.randint(1,6) + 2})
        elif Enemy == "Orc":
            enemyDict[Enemy].update({"Damage": random.randint(1, 12) + 3})
        elif Enemy == "Troll":
            enemyDict[Enemy].update({"Damage": random.randint(1, 6) + random.randint(1, 6) + 4})
        elif Enemy == "Mindflayer":
            enemyDict[Enemy].update({"Damage": random.randint(1,10) + random.randint(1,10) + 4})
        else:
            enemyDict[Enemy].update({"Damage": random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4})

        if Move == 1:
            Dice = random.randint(1, 20) + DiceCharge
            print("you got a", str(Dice))
            time.sleep(1)
            if Dice == 20:
                print("It was a critical hit!")
                time.sleep(1)
                print(f"{Hero} did {((partyDict[str(Hero)]["Damage"]) * 2)} damage")
                EHP -= (2 * (partyDict[str(Hero)]["Damage"]))

            elif Dice + partyDict[str(Hero)]["AtkMod"] > enemyDict[str(Enemy)]["AC"]:
                print(f"{Hero} did {(partyDict[str(Hero)]["Damage"])} damage")
                EHP -= (partyDict[str(Hero)]["Damage"])

            elif Dice == 1:
                print(f"{Hero} missed")

            else:
                print(f"{Hero} missed")

            if HP <= 0:
                Turn = 3
            elif EHP <= 0:
                Turn = 4
            else:
                Turn = 2

            Move = 0
            time.sleep(1.5)

    elif Turn == 2:
        if Enemy != "Secret":
            Dice = random.randint(1, 20) + DiceCharge
            print(f"{Enemy} got a", str(Dice))
            time.sleep(1)
            if Dice == 20:
                print("It was a critical hit!")
                time.sleep(1)
                print(f"{Enemy} did {((enemyDict[str(Enemy)]["Damage"]) * 2)} damage")
                HP -= (2 * (enemyDict[str(Enemy)]["Damage"]))

            elif Dice + enemyDict[str(Enemy)]["AtkMod"] > partyDict[str(Hero)]["AC"]:
                print(f"{Enemy} did {(enemyDict[str(Enemy)]["Damage"])} damage")
                HP -= (enemyDict[str(Enemy)]["Damage"])

            elif Dice == 1:
                print(f"{Enemy} missed")

            else:
                print(f"{Enemy} missed")

        if HP <= 0:
            Turn = 3
        elif EHP <= 0:
            Turn = 4
        else:
            Turn = 1

        time.sleep(1.5)

    elif Turn == 3:
        print("You lose!")
        Fight = False

    else:
        if Hidden == 1:
            print("You win!")
            time.sleep(1)
            print("But . . . ")
            time.sleep(1)
            print("There is some secret options (Not done yet)")
            time.sleep(1)
            print("If, when it says 'press one to start,' you type 50, you will unlock new abilities to try fighting the harder foes.")
            time.sleep(2)
            print("Also, if, when it says 'pick an enemy,' you type 67, you will unlock a new boss to try fighting.")
            time.sleep(2)
            print("Make sure to use the abilities. You're gonna need them. >:)")
            Fight = False