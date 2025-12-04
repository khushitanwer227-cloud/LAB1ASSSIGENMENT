#--------------------------------------------
# Name: Khushi 
# Project Title: Daily Calorie Tracker CLI
# --------------------------------------------

import time
from datetime import datetime

# Welcome message and introduction
print("\n Welcome to the Daily Calorie Tracker CLI Tool!")
print("You can log your meals and calories to track your daily consumption.")
print("At the end, you'll see total & average calories and limit status.\n")

# Task 2: Input & Data Collection
meal_names = []
meal_calories = []

num_meals = int(input("How many meals do you want to enter today? → "))

for i in range(num_meals):
    name = input(f"Enter meal {i+1} name (e.g., Breakfast, Lunch) → ")
    calories = float(input(f"Enter calories for {name} → "))
    
    meal_names.append(name)
    meal_calories.append(calories)

# Task 3: Perform calorie calculations
total_cal = sum(meal_calories)
avg_cal = total_cal / num_meals

daily_limit = float(input("\nEnter your daily calorie limit → "))

# Task 4 & 5: Warning system using comparison operator
print("\n Your Daily Calorie Report\n")
print("Meal Name\tCalories")
print("-----------------------------------")

for i in range(num_meals):
    print(f"{meal_names[i]}\t\t{meal_calories[i]}")

print("-----------------------------------")
print(f"Total:\t\t{total_cal:.2f}")
print(f"Average:\t{avg_cal:.2f}")

if total_cal > daily_limit:
    status = " Warning: Calorie limit EXCEEDED!"
    print("\n" + status)
else:
    status = " Success: You are within the daily limit."
    print("\n" + status)

# Task 6 (Bonus): Save session log to file with timestamp
save = input("\nDo you want to save this report? (yes / no) → ").strip().lower()

if save == "yes":
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write("Daily Calorie Tracker Log\n")
        file.write(f"Timestamp: {datetime.now()}\n\n")
        for i in range(num_meals):
            file.write(f"{meal_names[i]} → {meal_calories[i]} calories\n")
        file.write(f"\nTotal Calories: {total_cal:.2f}")
        file.write(f"\nAverage Calories: {avg_cal:.2f}")
        file.write(f"\nDaily Limit: {daily_limit}")
        file.write(f"\nStatus: {status}\n")

    print(f"\n Report saved successfully as {filename} ")

print("\nThank you for using the Calorie Tracker CLI! Stay healthy 💪😊\n")


