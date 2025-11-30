def city_country_finder():
    """Program 2: Find which country a city belongs to"""
    print("=" * 60)
    print("PROGRAM 2: CITY COUNTRY FINDER")
    print("=" * 60)
    print()

    # Database: country -> list of cities
    db = {
        "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth"],
        "UAE": ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"],
        "India": ["Mumbai", "Bangalore", "Chennai", "Delhi"],
    }

    # Create a reverse lookup (lowercased) for fast, case-insensitive search
    city_to_country = {}
    for country, cities in db.items():
        for c in cities:
            city_to_country[c.lower()] = country

    while True:
        city = input("Enter a city name (or type 'quit' to exit): ").strip()
        if not city:
            print("Please enter a city name (or 'quit' to exit).")
            continue

        if city.lower() == "quit":
            print("Goodbye!")
            break

        country = city_to_country.get(city.lower())
        if country:
            print(f"{city} is in {country}.")
        else:
            print(f"Sorry, {city} is not in our database.")
        print()

if __name__ == "__main__":
    city_country_finder()
