print("TWO MORE QUESTIONS, BABY!")
print("Think of something and I'll try to guess it!")

place = input("Question 1) Does it belong inside or outside or both? ")
alive = input("Question 2) Is it alive? ")

if place == "inside" and alive == "alive":
  print("I guess a houseplant!")
if place == "outside" and alive == "alive":
  print("I guess a bison!")
if place == "both" and alive == "alive":
  print("I guess a dog!")
if place == "inside" and alive == "not alive":
  print("I guess a shower curtain!")
if place == "outside" and alive == "not alive":
  print("I guess a billboard!")
if place == "both" and alive == "not alive":
  print("I guess a cell phone!")
