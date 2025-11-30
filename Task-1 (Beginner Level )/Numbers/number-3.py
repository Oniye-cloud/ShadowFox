distance = 490  # meters
time_minutes = 7
time_seconds = time_minutes * 60  # convert to seconds

speed = distance / time_seconds
print(f"Distance: {distance} meters")
print(f"Time: {time_minutes} minutes = {time_seconds} seconds")
print(f"Speed: {speed} meters per second")
print(f"Speed (no decimal): {int(speed)} meters per second")