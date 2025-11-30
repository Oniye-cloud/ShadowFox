def bmi_calculator():
    print("\nBMI Calculator Running...\n")


def city_country_finder():
    print("\nCity Country Finder Running...\n")


def same_country_checker():
    print("\nSame Country Checker Running...\n")


def jumping_jacks_workout():
    print("\n" + "=" * 60)
    print("JUMPING JACKS WORKOUT")
    print("=" * 60)
    print()
    
    total_jacks = 100
    jacks_per_set = 10
    completed_jacks = 0
    
    print(f"Let's complete {total_jacks} jumping jacks!")
    print(f"You'll do {jacks_per_set} at a time.\n")
    
    for set_num in range(1, (total_jacks // jacks_per_set) + 1):
        completed_jacks += jacks_per_set
        print(f"Set {set_num}: Complete {jacks_per_set} jumping jacks!")
        print(f"Completed so far: {completed_jacks}\n")
        
        if completed_jacks >= total_jacks:
            print("🎉 Congratulations! You finished the workout! 🎉")
            break
        
        tired = input("Are you tired? (yes/y or no/n): ").lower()
        
        if tired in ["yes", "y"]:
            skip = input("Do you want to skip the rest? (yes/y or no/n): ").lower()
            
            if skip in ["yes", "y"]:
                print(f"\nYou completed a total of {completed_jacks} jumping jacks.")
                break
            else:
                remaining = total_jacks - completed_jacks
                print(f"\nGreat! {remaining} jumping jacks to go!\n")
        else:
            remaining = total_jacks - completed_jacks
            print(f"\nAwesome! {remaining} remaining.\n")


def main():
    while True:
        print("\n" + "=" * 60)
        print("WORKOUT PROGRAM MENU")
        print("=" * 60)
        print("1. BMI Calculator")
        print("2. Jumping Jacks Workout")
        print("3. City Country Finder")
        print("4. Same Country Checker")
        print("5. Exit")
        print()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            bmi_calculator()
        elif choice == "2":
            jumping_jacks_workout()
        elif choice == "3":
            city_country_finder()
        elif choice == "4":
            same_country_checker()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option! Choose 1–5.")


if __name__ == "__main__":
    main()
