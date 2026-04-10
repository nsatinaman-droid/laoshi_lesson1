import math

# Prompt the user for the radius
radius = float(input("Enter the radius: "))

# Calculate the area of the circle
area = math.pi * radius ** 2

# Calculate the volume of the sphere
volume = (4 / 3) * math.pi * radius ** 3

# Print the results
print(f"Area of the circle: {area}")
print(f"Volume of the sphere: {volume}")