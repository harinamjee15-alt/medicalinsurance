import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("insurance.csv")

plt.figure(figsize=(12, 10))

# 1. Line Plot
plt.subplot(3, 2, 1)
plt.plot(df["age"], df["charges"], marker="o")
plt.title("Age vs Charges")

# 2. Bar Graph
plt.subplot(3, 2, 2)
gender = df["sex"].value_counts()
plt.bar(gender.index, gender.values)
plt.title("Gender Count")

# 3. Pie Chart
plt.subplot(3, 2, 3)
smoker = df["smoker"].value_counts()
plt.pie(smoker.values, labels=smoker.index, autopct="%1.1f%%")
plt.title("Smoker")

# 4. Histogram
plt.subplot(3, 2, 4)
plt.hist(df["age"], bins=5)
plt.title("Age Distribution")

# 5. Scatter Plot
plt.subplot(3, 2, 5)
plt.scatter(df["bmi"], df["charges"])
plt.title("BMI vs Charges")

plt.tight_layout()
plt.show()