1.
total = 0
n = 1
while n <= 10:
  total += n
  n += 1

print(total)

2. 
total = 0
n = 100
while n <= 200:
  total += n
  n += 1

print(total)

3.
x = 100
y = 200
total1 = 0
total2 = 0

while x <= 200:
  total1 += x
  x += 1
while y <= 300:
  total2 += y
  y += 1
difference = total1 - total2
print(difference)

4.
n = 1000
total = 0
while n <= 10000:
  total += n
  n += 5
print(total)

5. 
n = 5
total = 0
while n <= 100:
  if n % 3 != 0:
    total += n
  n += 5
print(total)
