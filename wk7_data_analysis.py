# Task 1: Load and Explore the Iris Dataset

# Import necessary libraries
from sklearn.datasets import load_iris
import pandas as pd

# Load the Iris dataset from sklearn
iris = load_iris()

# Convert the dataset into a pandas DataFrame
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)

# Add the species column using the target values
df["species"] = iris.target_names[iris.target]

# Display the first few rows to inspect the data
print("🔍 First 5 rows of the dataset:")
print(df.head())

# Check the structure of the dataset
print("\n📊 Data types and structure:")
print(df.info())

# Check for missing values
print("\n❓ Missing values per column:")
print(df.isnull().sum())

# Clean the dataset (if needed)
# Fill missing values with column mean (not needed here, but shown for practice)
df.fillna(df.mean(), inplace=True)


# Task 2: Basic Data Analysis

# Compute basic statistics for numerical columns
print("📈 Descriptive statistics:")
print(df.describe())

# Group by species and compute mean of each numerical column
grouped = df.groupby("species").mean()
print("\n📊 Mean values grouped by species:")
print(grouped)

# Identify patterns (printed as observations)
print("\n🔍 Observations:")
print("- Setosa has the smallest petal measurements.")
print("- Virginica tends to have the largest petal and sepal lengths.")
print("- Versicolor is intermediate in most features.")


# Task 3: Data Visualization
import matplotlib.pyplot as plt
import seaborn as sns

# Set Seaborn style for better visuals
sns.set(style="whitegrid")

# 1️⃣ Line Chart: Simulate time-series for petal length
df["day"] = pd.date_range(start="2025-01-01", periods=len(df), freq="D")

plt.figure(figsize=(10, 5))
sns.lineplot(x="day", y="petal length (cm)", data=df)
plt.title("📅 Petal Length Over Time")
plt.xlabel("Date")
plt.ylabel("Petal Length (cm)")
plt.tight_layout()
plt.show()

# 2️⃣ Bar Chart: Average petal length per species
plt.figure(figsize=(6, 4))
sns.barplot(x=grouped.index, y=grouped["petal length (cm)"])
plt.title("📊 Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.tight_layout()
plt.show()

# 3️⃣ Histogram: Distribution of sepal width
plt.figure(figsize=(6, 4))
sns.histplot(df["sepal width (cm)"], bins=20, kde=True)
plt.title("📉 Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.tight_layout()
plt.show()

# 4️⃣ Scatter Plot: Sepal vs Petal Length
plt.figure(figsize=(6, 4))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="species", data=df)
plt.title("🔘 Sepal vs Petal Length by Species")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.tight_layout()
plt.show()
