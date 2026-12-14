**Boolean operators (and/or/not)**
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

**Loops**
1. 
n = 0
while n <= 100:
  print(n)
  n += 3

for x in range(0, 101, 3):
  print(x)

2. 
n = 1
total = 0
while n <= 1000:
  if n % 3 == 0:
    if n % 5 == 0:
      if n % 30 != 0:
        total += n
  n += 1
print(total)

or

n = 1
total = 0
while n <= 1000:
  if n % 3 == 0 and n % 5 == 0 and n % 30 != 0:
    total += n
  n += 1
print(total)

3. 
even_sum = 0
odd_sum = 0
num_count = 0
while num_count < 10:
  num = int(input("Enter a number: "))
  if num % 2 == 0:
    even_sum += num
  else:
    odd_sum += num
  num_count += 1
  
print(f"The sum of even numbers is {even_sum}")
print(f"The sum of odd numbers is {odd_sum}")

4. 
sentence = input("Enter a sentence and I will calculate the score of your sentence: ")
score = 0
individual_score = ""
for char in sentence:
  if char == "a" or char == "e" or char == "i" or char == "o" or char == "e" or char == "u":
    score += 2
    individual_score += "2"
  elif char == " ":
    individual_score += "0"
  else:
    score += 1
    individual_score += "1"
print(sentence)
print(individual_score)
print(f"Your score is {score}!")
