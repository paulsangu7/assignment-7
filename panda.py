import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Load and Explore Dataset

# 1 Load the CSV file
df = pd.read_csv("math.csv", sep=';')

# Inspect first few rows
print("First 5 rows of dataset:")
print(df.head())

# Explore structure, data types, missing values
print("\nDataset info:")
print(df.info())

print("\nMissing values per column:")
print(df.isnull().sum())

# Clean dataset (fill missing numerical values with mean)
df.fillna(df.mean(numeric_only=True), inplace=True)
# Optional: drop rows with missing categorical data
df.dropna(inplace=True)

# -----------------------------
# Task 2: Basic Data Analysis
# -----------------------------

# 1️⃣ Basic statistics
print("\nBasic statistics:")
print(df.describe())

# 2️⃣ Grouping example: Average G3 (final grade) by sex
avg_grade_by_sex = df.groupby('sex')['G3'].mean()
print("\nAverage final grade (G3) by sex:")
print(avg_grade_by_sex)

# 3️⃣ Interesting patterns: For example, correlation between study time and final grade
correlation = df[['studytime', 'G3']].corr()
print("\nCorrelation between study time and final grade (G3):")
print(correlation)

# -----------------------------
# Task 3: Data Visualization
# -----------------------------

# 1️⃣ Line chart: Trend of final grades (G3) over absences
plt.figure(figsize=(6,4))
plt.plot(df['absences'], df['G3'], marker='o', linestyle='-')
plt.title("Final Grade vs Absences")
plt.xlabel("Absences")
plt.ylabel("Final Grade (G3)")
plt.grid(True)
plt.tight_layout()
plt.show()

# 2️⃣ Bar chart: Average G3 by sex
avg_grade_by_sex.plot(kind='bar', color=['skyblue', 'salmon'])
plt.title("Average Final Grade (G3) by Sex")
plt.ylabel("Average G3")
plt.xlabel("Sex")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3️⃣ Histogram: Distribution of final grades
plt.hist(df['G3'], bins=10, color='lightgreen', edgecolor='black')
plt.title("Distribution of Final Grades (G3)")
plt.xlabel("G3")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4️⃣ Scatter plot: Study time vs final grade
plt.scatter(df['studytime'], df['G3'], color='purple')
plt.title("Study Time vs Final Grade (G3)")
plt.xlabel("Study Time (hours per week)")
plt.ylabel("Final Grade (G3)")
plt.grid(True)
plt.tight_layout()
plt.show()