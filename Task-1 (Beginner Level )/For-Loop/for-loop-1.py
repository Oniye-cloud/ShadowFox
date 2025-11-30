#!/usr/bin/env python3
"""Simple For Loop Programs - Dice Rolling and Jumping Jacks"""

import random

print("=" * 60)
print("CHOOSE A PROGRAM TO RUN:")
print("=" * 60)
print("1. Dice Rolling Simulation")
print("2. Jumping Jacks Workout")
print()

choice = input("Enter your choice (1 or 2): ")

# Program 1: Dice Rolling Simulation
if choice == "1":
    print("\n" + "=" * 60)
    print("DICE ROLLING SIMULATION")
    print("=" * 60)
    print()
    
    num_rolls = 20
    rolls = []
    count_six = 0
    count_one = 0
    count_two_sixes_in_row = 0
    
    print(f"Rolling a six-sided die {num_rolls} times...\n")
    
    for i in range(num_rolls):
        roll = random.randint(1, 6)
        rolls.append(roll)
        print(f"Roll {i + 1}: {roll}")
        
        # Count sixes
        if roll == 6:
            count_six += 1
        
        # Count ones
        if roll == 1:
            count_one += 1
        
        # Check for two sixes in a row
        if i > 0 and rolls[i] == 6 and rolls[i - 1] == 6:
            count_two_sixes_in_row += 1
    
    # Print statistics
    print("\n" + "-" * 60)
    print("STATISTICS:")
    print("-" * 60)
    print(f"Total rolls: {num_rolls}")
    print(f"Number of times you rolled a 6: {count_six}")
    print(f"Number of times you rolled a 1: {count_one}")
    print(f"Number of times you rolled two 6s in a row: {count_two_sixes_in_row}")