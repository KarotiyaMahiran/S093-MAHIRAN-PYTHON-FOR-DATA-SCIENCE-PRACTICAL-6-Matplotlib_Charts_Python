# ==========================================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : Matplotlib Charts (Part 2)
# ==========================================================

import matplotlib.pyplot as plt
import numpy as np

print("========================================")
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")
print("========================================")

# ----------------------------------------------------------
# Required Data
# ----------------------------------------------------------

# Line Plot Data
x = [10, 20, 30, 40, 50]
y = [15, 35, 55, 75, 95]

# Bar Chart Data
categories = [
    "Data Structures",
    "Scala for DS",
    "Operating System",
    "Python for DS"
]

scores = [78, 69, 85, 72]

# Scatter Plot Data
x1 = [2, 4, 6, 8, 10, 12, 14]
y1 = [35, 48, 60, 72, 84, 95, 110]

# Histogram Data
data = np.random.normal(60, 12, 100)

# ==========================================================
# 7. HISTOGRAM
# ==========================================================

plt.figure(figsize=(6,4))
plt.hist(data, bins=20)
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# ==========================================================
# 8. TWO PLOTS IN ONE FIGURE
# ==========================================================

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(x, y, marker="o")
plt.title("Line Plot")
plt.xlabel("Numbers")
plt.ylabel("Values")

plt.subplot(1,2,2)
plt.bar(categories, scores)
plt.title("Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.xticks(rotation=15)

plt.tight_layout()
plt.show()

# ==========================================================
# 9. FOUR SUBPLOTS (2 x 2)
# ==========================================================

plt.figure(figsize=(10,8))

plt.subplot(2,2,1)
plt.plot(x, y, color="blue", marker="o")
plt.title("Line Plot")

plt.subplot(2,2,2)
plt.bar(categories, scores)
plt.title("Bar Chart")
plt.xticks(rotation=20)

plt.subplot(2,2,3)
plt.scatter(x1, y1, color="green", s=100)
plt.title("Scatter Plot")

plt.subplot(2,2,4)
plt.hist(data, bins=20)
plt.title("Histogram")

plt.tight_layout()
plt.show()

# ==========================================================
# 10. MONTHLY SALES COMPARISON
# ==========================================================

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales_2023 = [170, 210, 240, 310, 295, 360]
sales_2024 = [190, 235, 280, 330, 315, 420]

plt.figure(figsize=(8,5))

plt.plot(
    months,
    sales_2023,
    color="blue",
    linestyle="--",
    marker="o",
    linewidth=2,
    label="Sales 2023"
)

plt.plot(
    months,
    sales_2024,
    color="green",
    linestyle="-",
    marker="s",
    linewidth=2,
    label="Sales 2024"
)

plt.title("Monthly Sales Comparison (2023 vs 2024)")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()

highest = max(sales_2024)
index = sales_2024.index(highest)

plt.annotate(
    "Highest Sales",
    xy=(months[index], highest),
    xytext=(months[index], highest + 20),
    arrowprops=dict(arrowstyle="->")
)

plt.savefig("sales_comparison.png")

plt.show()

print("\n========================================")
print("Practical Completed Successfully")
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")
print("========================================")
