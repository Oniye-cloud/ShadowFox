justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

print("JUSTICE LEAGUE LIST OPERATIONS")

print()

# Initial state
print("Initial Justice League:")
print(justice_league)
print()



# Task 3: Move Wonder Woman to the beginning
print("-" * 60)
print("Task 3: Wonder Woman becomes the leader")
print("-" * 60)
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("After moving Wonder Woman to the beginning:")
print(justice_league)
print()