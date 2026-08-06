# ==========================================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : Matplotlib Charts
# ==========================================================

import matplotlib.pyplot as plt
import numpy as np

print("========================================")
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")
print("========================================")

# ==========================================================
# 1. LINE PLOT BASICS
# ==========================================================

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.figure(figsize=(6,4))
plt.plot(x, y)

plt.title("Simple Line Plot")
plt.xlabel("Numbers")
plt.ylabel("Doubles")

plt.show()

# ==========================================================
# 2. CUSTOMIZE LINE PLOT
# ==========================================================

plt.figure(figsize=(6,4))
plt.plot(x,
         y,
         color="red",
         linestyle="--",
         marker="o",
         linewidth=2)

plt.title("Customized Line Plot")
plt.xlabel("Numbers")
plt.ylabel("Doubles")

plt.grid(True)

plt.show()

# ==========================================================
# 3. BAR CHART
# ==========================================================

categories = [
    "Data Structures",
    "Scala for DS",
    "Operating System",
    "Python for DS"
]

scores = [65, 70, 74, 60]

plt.figure(figsize=(8,5))
plt.bar(categories, scores)

plt.title("Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")

plt.show()

# ==========================================================
# 4. HORIZONTAL BAR CHART
# ==========================================================

plt.figure(figsize=(8,5))
plt.barh(categories, scores)

plt.title("Horizontal Bar Chart")
plt.xlabel("Scores")
plt.ylabel("Subjects")

plt.show()

# ==========================================================
# 5. PIE CHART
# ==========================================================

explode = [0, 0, 0, 0.2]

plt.figure(figsize=(7,7))

plt.pie(
    scores,
    labels=categories,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Scores")

plt.show()

# ==========================================================
# 6. SCATTER PLOT
# ==========================================================

x1 = [5, 7, 8, 7, 6, 9, 5]
y1 = [99, 86, 87, 88, 100, 86, 103]

plt.figure(figsize=(6,4))

plt.scatter(
    x1,
    y1,
    color="green",
    s=100
)

plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.grid(True)

plt.show()
