radius = 84  # meters
pi = 3.14

# Calculate pond area
pond_area = pi * radius ** 2
print(f"Pond radius: {radius} meters")
print(f"Pond area: {pond_area} square meters")

# Calculate total water
water_per_sqm = 1.4  # liters
total_water = pond_area * water_per_sqm
print(f"Water per square meter: {water_per_sqm} liters")
print(f"Total water in pond: {total_water} liters")
print(f"Total water (no decimal): {int(total_water)} liters")
print()