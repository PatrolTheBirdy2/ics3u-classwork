import random

cpu = random.randint(1,11)
user = int(input("Im thinking of a number from 1 to 10. What is it? "))
if user == cpu:
  print(f"Thats right! My number was {cpu}!")
else:
  print(f"Sorry, but I was really thinking of {cpu}.")
