1.
val1 = int(input("Enter a value: "))
val2 = int(input("Enter another value: "))
if val1 + val2 == 6 or abs(val1 - val2) == 6 or val1 == 6 or val2 == 6:
  print("Amazing!")
else:
  print("Meh.")

2. 
day = int(input("""What day of the week is it?
0 = Sun
1 = Mon
2 = Tue
3 = Wed
4 = Thu
5 = Fri
6 = Sat
"""))
vacation = input("Are we on vacation? (Respond with Yes or No) ")

if vacation == "No":
  if day > 0 and day < 6:
    print(f"Day {day}, not on vacation → 7:00")
  else:
    print(f"Day {day}, not on vacation → 10:00")
if vacation == "Yes":
  if day > 0 and day < 6:
    print(f"Day {day}, on vacation → 10:00")
  else:
    print(f"Day {day}, on vacation → off")
