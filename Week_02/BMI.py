#user input
weight = float(input("Please enter your weight in kilograms : "))
height = float(input("Please enter your height in meters : "))

#BMI Formula
BMI = weight / (height ** 2)

#Comparing the BMI
if BMI < 18.5:
    BMI_classification = "Underweight"
elif 18.5 <= BMI <= 24.9:
    BMI_classification = "Normal Wieght"
elif 25 <= BMI <= 29.9:
    BMI_classification = "Overweight"
else:
    BMI_classification = "Obese"

print(f"You'r BMI score is {BMI} and the interpretation is {BMI_classification}.")