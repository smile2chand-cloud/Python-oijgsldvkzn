height = float(input("Enter the height in cm: "))
weight = float(input("Enter the weight in kg: "))
BMI = weight / (height / 100) ** 2
print("Your BMI is:", BMI)
if BMI < 18.4 and BMI < 24.9:
    print("You are Healthy.")
elif BMI < 18.4:
    print("You are Underweight.")
else:
    print("You are Overweight.")
