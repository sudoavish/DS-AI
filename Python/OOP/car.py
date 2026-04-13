class Car:
    def __init__(self, make, model):
        # These are instance variables created during initialization
        self.make = make
        self.model = model
        # We can even add more right here
        self.mileage = 0

# Create two different cars
car1 = Car("Toyota", "Corolla")
car2 = Car("Tesla", "Model 3")

# At this moment both cars have: make, model, mileage

# ──────────────────────────────────────────────
# 1. Adding instance variables dynamically (anytime)
# ──────────────────────────────────────────────
car1.color = "Red"           # added only to car1
car1.owner = "Avish"         # added only to car1

car2.autopilot = True        # added only to car2
car2.battery_level = 85      # added only to car2

# car1 does NOT have autopilot or battery_level
# car2 does NOT have color or owner

print("car1 attributes:", dir(car1))   # shows color, owner, etc.
print("car2 attributes:", dir(car2))   # shows autopilot, battery_level, etc.

if hasattr(car1, 'color'):
    print("car1 color is:", car1.color)   # → Red

if hasattr(car2, 'color'):
    print("car2 color is:", car2.color)   # → nothing (no error!)
else:
    print("car2 has no color attribute")    