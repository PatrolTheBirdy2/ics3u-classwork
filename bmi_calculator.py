height = float(input("What is your height in meters? "))
weight = float(input("What is your weight in kg? "))
BMI = weight/height**2
if BMI < 15:
  print("BMI CATEGORY: very severely underweight")
if BMI >= 15 and BMI <= 16:
  print("BMI CATEGORY: severely underweight")
if BMI >= 16.1 and BMI <= 18.4:
  print("BMI CATEGORY: underweight")
if BMI >= 18.5 and BMI <= 24.9:
  print("BMI CATEGORY: normal weight")
if BMI >= 25 and BMI <= 29.9:
  print("BMI CATEGORY: overweight")
if BMI >= 30 and BMI <= 34.9:
  print("BMI CATEGORY: moderately obese")
if BMI >= 35 and BMI <= 39.9:
  print("BMI CATEGORY: severely obese")
if BMI >= 40:
  print("BMI CATEGORY: very severely (morbidly) obese")
