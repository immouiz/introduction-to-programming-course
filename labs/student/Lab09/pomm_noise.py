# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
print(data.shape)
print(data[:3])

# Column 7 (whole metres of east) is the same on every line.
e0 = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=7)
print(np.unique(e0))

# Step 2. Make year, east_mm and north_mm from the three columns.
year = data[:, 0]
east_mm = data[:, 1] * 1000
north_mm = data[:, 2] * 1000

# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
before = year < 2004.742
print(before.sum())
t = year[before]
east = east_mm[before]
print(t[0], t[-1])

# Step 4. Plot east against t. Save results/east_raw.png.
plt.plot(t, east, ".", markersize=2)
plt.xlabel("Year")
plt.ylabel("East position (mm)")
plt.title("POMM east position before the 2004 earthquake")
plt.savefig("results/east_raw.png")
plt.close()

# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.
slope, intercept = np.polyfit(t, east, 1)
print(slope, intercept)

# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t + intercept
residual = east - trend

plt.plot(t, residual, ".", markersize=2)
plt.axhline(0, color="black")
plt.xlabel("Year")
plt.ylabel("East residual (mm)")
plt.title("POMM east after removing the straight line")
plt.savefig("results/east_residual.png")
plt.close()

# Step 7. Print the standard deviation of east and of residual.
print(np.std(east))
print(np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.
assert abs(slope - (-23.817)) < 0.01
assert abs(np.std(residual) - 5.501) < 0.01
print("East checks passed.")


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
