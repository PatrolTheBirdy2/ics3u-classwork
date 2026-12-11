print("WELCOME TO OLIVER'S MALICIOUS MANSION!")
option1 = input("You just entered the mansion. Would you like to go to the basement or the kitchen? ")
if option1 == "basement":
    a1 = input("It's dark and you feel scared. Would you like to go back upstairs or continue? ")
    if a1 == "upstairs":
        a1_2 = input("There is a shadowy figure. Approach or run? ")
        if a1_2 == "approach":
            print("He moves faster than you can react. You died.")
        if a1_2 == "run":
            print("There's nowhere to run. He catches up. You died.")
    if a1 == "continue":
        b1 = input("A creature with red eyes stares you down. Continue or run? ")
        if b1 == "continue":
            print("The creature leaps upon you. You died.")
        if b1 == "run":
            print("The creature bounds after you and catches up. You died.")
if option1 == "kitchen":
    a2 = input("There is a knife and a crowbar. Which one will you pick up? ")
    if a2 == "knife":
        a2_2 = input("There is a shadowy figure in the hallway. Fight or run? ")
        if a2_2 == "fight":
            print("You stood no chance. You died.")
        if a2_2 == "run":
            print("There is no escape. You died.")
    if a2 == "crowbar":
        a2_3 = input("There is a shadowy figure in the hallway. Fight or run? ")
        if a2_3 == "fight":
            print("You are too weak. You died.")
        if a2_3 == "run":
            print("You tore down the door lock with the crowbar and escaped.")
            
