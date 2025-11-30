print("1. BMI Calculator")
print("2. City Country Finder")
print("3. Same Country Checker")
print()

choice = input("Enter your choice (1, 2, or 3): ")

# Program 1: BMI Calculator
if choice == "1":
    print("\n" + "=" * 60)
    print("BMI CALCULATOR")
    print("=" * 60)
    
    height = float(input("Enter height in meters: "))
    weight = float(input("Enter weight in kilograms: "))
    
    bmi = weight / (height ** 2)
    print(f"\nYour BMI is: {bmi:.2f}")
    
    if bmi >= 30:
        print("Category: Obesity")
    elif bmi >= 25:
        print("Category: Overweight")
    elif bmi >= 18.5:
        print("Category: Normal")
    else:
        print("Category: Underweight")

# Program 2: City Country Finder
elif choice == "2":
    print("\n" + "=" * 60)
    print("CITY COUNTRY FINDER")
    print("=" * 60)
    
    Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
    UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
    India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
    
    city = input("Enter a city name: ")
    
    if city in Australia:
        print(f"{city} is in Australia")
    elif city in UAE:
        print(f"{city} is in UAE")
    elif city in India:
        print(f"{city} is in India")
    else:
        print(f"Sorry, {city} is not in our database")

# Program 3: Same Country Checker
elif choice == "3":
    print("\n" + "=" * 60)
    print("SAME COUNTRY CHECKER")
    print("=" * 60)
    
    Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
    UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
    India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
    
    city1 = input("Enter the first city: ")
    city2 = input("Enter the second city: ")
    
    country1 = None
    country2 = None
    
    if city1 in Australia:
        country1 = "Australia"
    elif city1 in UAE:
        country1 = "UAE"
    elif city1 in India:
        country1 = "India"
    
    if city2 in Australia:
        country2 = "Australia"
    elif city2 in UAE:
        country2 = "UAE"
    elif city2 in India:
        country2 = "India"
    
    if country1 is None or country2 is None:
        print("One or both cities are not in our database")
    elif country1 == country2:
        print(f"Both cities are in {country1}")
    else:
        print("They don't belong to the same country")

else:
    print("Invalid choice!")

print("\nProgram finished!")