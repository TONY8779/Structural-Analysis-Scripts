# Assignment: Simply Supported Beam Analysis
# Calculating deflection for UDL load

# Input Data (all in mm and N)
width = 200
depth = 400
length = 5000  # 5 meter span

# Load is 10 kN/m
load = 10 
E = 200000 # Young's Modulus for Steel

print("--- Starting Calculation ---")
print("Beam Size:", width, "x", depth)

# Step 1: Calculate Moment of Inertia (I)
# Formula is bd^3 / 12
I = (width * (depth ** 3)) / 12
print("Moment of Inertia:", I)

# Step 2: Calculate Deflection
# Formula: 5wL^4 / 384EI
numerator = 5 * load * (length ** 4)
denominator = 384 * E * I

deflection = numerator / denominator

print("Calculated Deflection:", deflection, "mm")

# Step 3: Safety Check
# Limit is Length / 250
limit = length / 250

if deflection < limit:
    print("Result: Beam is Safe")
else:
    print("Result: Beam will FAIL")
