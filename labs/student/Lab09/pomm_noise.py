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
def detrend(t, x):
    slope, intercept = np.polyfit(t, x, 1)
    residual = x - (slope * t + intercept)
    return slope, intercept, residual


# Test 1: points exactly on x = 2t + 1.
t_test = np.array([0.0, 1.0, 2.0])
x_test = np.array([1.0, 3.0, 5.0])
s, i, r = detrend(t_test, x_test)
assert abs(s - 2) < 1e-9
assert abs(i - 1) < 1e-9
assert np.all(np.abs(r) < 1e-9)

# Test 2: middle point moved up. Residuals are -1/3, 2/3, -1/3.
x_test = np.array([1.0, 4.0, 5.0])
s, i, r = detrend(t_test, x_test)
assert abs(s - 2) < 1e-9
assert abs(i - 4 / 3) < 1e-9
assert abs(np.std(r) - 0.4714) < 0.0001

# Test 3: same answer as steps 5 and 6.
s, i, r = detrend(t, east)
assert abs(np.std(r) - np.std(residual)) < 1e-9
print("detrend tests passed.")

# H2. Detrend the North component with your function. Save results/north_residual.png.
north = north_mm[before]
north_slope, north_intercept, north_residual = detrend(t, north)
print(north_slope, np.std(north), np.std(north_residual))

plt.plot(t, north_residual, ".", markersize=2)
plt.axhline(0, color="black")
plt.xlabel("Year")
plt.ylabel("North residual (mm)")
plt.title("POMM north after removing the straight line")
plt.savefig("results/north_residual.png")
plt.close()

assert abs(north_slope - 28.993) < 0.01
assert abs(np.std(north_residual) - 3.988) < 0.01
print("North checks passed.")

# H3. Divide the Lab 07 offsets by your standard deviations.
east_ratio = 37.706 / np.std(residual)
north_ratio = 10.535 / np.std(north_residual)
print(east_ratio, north_ratio)

# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
crbt = np.loadtxt("data/CRBT.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
print(crbt.shape)
print(crbt[:1])
year_c = crbt[:, 0]
east_c_mm = crbt[:, 1] * 1000
north_c_mm = crbt[:, 2] * 1000

after = year_c >= 2005.0
print(after.sum())
tc = year_c[after]
east_c = east_c_mm[after]
north_c = north_c_mm[after]
print(tc[0], tc[-1])

east_c_slope, east_c_intercept, east_c_residual = detrend(tc, east_c)
north_c_slope, north_c_intercept, north_c_residual = detrend(tc, north_c)
print("East: ", east_c_slope, np.std(east_c), np.std(east_c_residual))
print("North:", north_c_slope, np.std(north_c), np.std(north_c_residual))

plt.plot(tc, east_c_residual, ".", markersize=2, label="east")
plt.plot(tc, north_c_residual, ".", markersize=2, label="north")
plt.axhline(0, color="black")
plt.xlabel("Year")
plt.ylabel("Residual (mm)")
plt.title("CRBT after removing the straight lines (2005 onward)")
plt.legend()
plt.savefig("results/crbt_residual.png")
plt.close()

assert abs(east_c_slope - (-26.878)) < 0.01
assert abs(north_c_slope - 34.763) < 0.01
assert abs(np.std(east_c_residual) - 2.486) < 0.01
assert abs(np.std(north_c_residual) - 2.842) < 0.01
print("CRBT checks passed.")
