# User Information Input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (meters): "))
hourly_salary = float(input("Enter your hourly salary: "))
worked_hours = float(input("Enter your worked hours: "))

# Calculations
current_year = 2026
birth_year = current_year - age
BMI = weight / (height * height)
total_salary = hourly_salary * worked_hours

# Final Results
print("\n" + "="*20)
print(f"Name: {name}")
print(f"Birth Year: {birth_year}")
print(f"BMI Result: {round(BMI, 2)}")
print(f"Total Salary: {total_salary} AZN")
print("="*20)