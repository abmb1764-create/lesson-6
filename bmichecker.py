weight=float(input("Enter your weight in kgs: "))
tall=float(input("Enter your hight in cm: "))
bmi=weight/(tall/100)**2
if bmi<=18.4:
    print("You are underweight")
elif bmi<=24.9:
    print("You are healthy")
elif bmi<=29.9:
    print("You are overweight")
elif bmi<=34.9:
    print("You are severly overweight")
elif bmi<=39.9:
    print("You are obese")
else:
    print("You are severly obese")