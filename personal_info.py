# Name: Amit 
# Project: Personal Information Manager
# Description: This program stores and displays personal information

# Step 1: Static Information
name = "Amit"
age = 21
city = "Delhi"
hobby = "Writing"

# Step 2: User Input
fav_food = input("Enter your favorite food: ").strip()
fav_color = input("Enter your favorite color: ").strip()

# Step 3: Input Validation
if fav_food == "":
    fav_food = "Not provided"

if fav_color == "":
    fav_color = "Not provided"

# Step 4: Calculate age in months
age_months = age * 12

# Step 5: Display Output
print("\n" + "="*30)
print(" PERSONAL INFORMATION ")
print("="*30)

print(f"Name : {name}")
print(f"Age : {age} years ({age_months} months)")
print(f"City : {city}")
print(f"Hobby : {hobby}")
print(f"Favorite Food : {fav_food}")
print(f"Favorite Color : {fav_color}")

print("="*30)
print("Thank you for using the program!")  #goodbye message