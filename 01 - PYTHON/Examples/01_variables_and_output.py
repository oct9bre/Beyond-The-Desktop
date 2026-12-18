"""A tiny report built from a few named values.

Run this file after reading the guides on variables and data types.
Nothing here is a trick: every line uses an idea explained in Basics.
"""

# A name describes its value. Unit suffixes (_m) remind a human what
# the number means -- Python itself does not track units.
station = "Downstream gauge"
water_level_m = 2.45
threshold_m = 2.0

# A comparison produces a bool. We store it so we can reuse it.
warning_active = water_level_m > threshold_m

# Passing several values to print separates them with a space.
print("Station:", station)
print("Water level:", water_level_m, "m")
print("Threshold:", threshold_m, "m")
print("Warning active:", warning_active)

# The same values can be used again without retyping them.
print("Level is", water_level_m, "m at", station)

# Try changing threshold_m to 3.0 and running the file again.
# Which output lines change? Which stay the same?
