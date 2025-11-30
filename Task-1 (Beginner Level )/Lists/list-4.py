justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

print("JUSTICE LEAGUE LIST OPERATIONS")

print()

# Initial state
print("Initial Justice League:")
print(justice_league)
print()



# Task 4: Separate Aquaman and Flash
print("-" * 60)
print("Task 4: Separate Aquaman and Flash")
print("-" * 60)
# First, let's find their positions
aquaman_index = justice_league.index("Aquaman")
flash_index = justice_league.index("Flash")
print(f"Aquaman is at index {aquaman_index}")
print(f"Flash is at index {flash_index}")

# Move Superman between them
# Remove Superman first
justice_league.remove("Superman")
# Insert Superman between Aquaman and Flash
# Since we need someone between them, we insert after Aquaman
insert_position = justice_league.index("Aquaman") + 1
justice_league.insert(insert_position, "Superman")
print("After moving Superman between Aquaman and Flash:")
print(justice_league)
print()