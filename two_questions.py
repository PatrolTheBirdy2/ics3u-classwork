print("Think of an object, and I'll try to guess it.")
ans1 = input("Question 1) Is it animal, vegetable, or mineral?")
ans2 = input("Question 2) Is it bigger than a breadbox?")
if ans1 == "Animal":
    if ans2 == "No":
        print("My guess is that you are thinking of asquirrel")
    else:
        print("My guess is that you are thinking of a moose")
if ans1 == "Vegetable":
    if ans2 == "No":
        print("My guess is that you are thinking of a carrot")
    else:
        print("My guess is that you are thinking of a watermelon")
if ans1 == "Mineral":
    if ans2 == "No":
        print("My guess is that your animal is a paperclip")
    else:
        print("My guess is that you are thinking of a camaro")

