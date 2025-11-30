def bmi_calculator():
    """Program 1: BMI Calculator"""
    print("=" * 60)
    print("PROGRAM 1: BMI CALCULATOR")
    print("=" * 60)
    print()

    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

    bmi = weight / (height ** 2)
    print(f"\nYour BMI is: {bmi:.2f}")

    if bmi < 18.5:
        print("You are Underweight")
    elif 18.5 <= bmi < 25:
        print("You are Normal")
    elif 25 <= bmi < 30:
        print("You are Overweight")
    else:
        print("You are Obese")

    print()


def city_country_finder():
    """Program 2: Find which country a city belongs to"""
    print("=" * 60)
    print("PROGRAM 2: CITY COUNTRY FINDER")
    print("=" * 60)
    print()

    Australia = ["sydney", "melbourne", "brisbane", "perth"]
    UAE = ["dubai", "abu dhabi", "sharjah", "ajman"]
    India = ["mumbai", "bangalore", "chennai", "delhi"]

    city = input("Enter a city name: ").strip().lower()

    if city in Australia:
        print(f"{city.title()} is in Australia")
    elif city in UAE:
        print(f"{city.title()} is in UAE")
    elif city in India:
        print(f"{city.title()} is in India")
    else:
        print(f"Sorry, {city.title()} is not in our database")
    print()


def same_country_checker():
    """Program 3: Check if two cities belong to the same country"""
    print("=" * 60)
    print("PROGRAM 3: SAME COUNTRY CHECKER")
    print("=" * 60)
    print()

    Australia = ["sydney", "melbourne", "brisbane", "perth"]
    UAE = ["dubai", "abu dhabi", "sharjah", "ajman"]
    India = ["mumbai", "bangalore", "chennai", "delhi"]

    city1 = input("Enter the first city: ").strip().lower()
    city2 = input("Enter the second city: ").strip().lower()

    def find_country(city):
        if city in Australia:
            return "Australia"
        elif city in UAE:
            return "UAE"
        elif city in India:
            return "India"
        return None

    country1 = find_country(city1)
    country2 = find_country(city2)

    if country1 is None or country2 is None:
        print("One or both cities are not in our database")
    elif country1 == country2:
        print(f"Both cities are in {country1}")
    else:
        print("They don't belong to the same country")

    print()


def main():
    """Main function to run all programs"""
    while True:
        print("\n" + "=" * 60)
        print("IF CONDITION PROGRAMS MENU")
        print("=" * 60)
        print("1. BMI Calculator")
        print("2. City Country Finder")
        print("3. Same Country Checker")
        print("4. Exit")
        print()

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            bmi_calculator()
        elif choice == "2":
            city_country_finder()
        elif choice == "3":
            same_country_checker()
        elif choice == "4":
            print("\nThank you for using the program!")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
