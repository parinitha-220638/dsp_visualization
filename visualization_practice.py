import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("/home/user/Desktop/Canada.csv")

# Year columns
years = df.columns[1:]

# Total immigration per country
df["Total"] = df[years].sum(axis=1)

# -------------------------------
# 1. Line Chart (Single Country Trend)
# -------------------------------
country = "India"
data = df[df["Country"] == country]

plt.figure(figsize=(10,4))
plt.plot(years.astype(int), data.iloc[0,1:], marker='o')
plt.title("India Immigration Trend")
plt.xlabel("Year")
plt.ylabel("Immigrants")
plt.grid()
plt.show()


# -------------------------------
# 2. Cumulative Trend
# -------------------------------
plt.figure(figsize=(10,4))
plt.plot(years.astype(int), data.iloc[0,1:].cumsum(), marker='o', color='green')
plt.title("India Cumulative Immigration Trend")
plt.xlabel("Year")
plt.ylabel("Cumulative Immigrants")
plt.grid()
plt.show()


# -------------------------------
# 3. Pie Chart (Distribution)
# -------------------------------
plt.figure(figsize=(6,6))
plt.pie(df["Total"], labels=df["Country"], autopct="%1.1f%%")
plt.title("Total Immigration Distribution")
plt.show()


# -------------------------------
# 4. Bar Chart (Comparison)
# -------------------------------
df_sorted = df.sort_values("Total", ascending=False)

plt.figure(figsize=(12,5))
plt.bar(df_sorted["Country"], df_sorted["Total"])
plt.xticks(rotation=45)
plt.title("Country-wise Immigration Comparison")
plt.show()


# -------------------------------
# 5. Top 5 Countries
# -------------------------------
top5 = df_sorted.head(5)

plt.figure(figsize=(6,6))
plt.pie(top5["Total"], labels=top5["Country"], autopct="%1.1f%%")
plt.title("Top 5 Countries Share")
plt.show()


# -------------------------------
# 6. Box Plot (Outliers)
# -------------------------------
plt.figure(figsize=(12,5))
plt.boxplot(df[years].values, labels=years)
plt.title("Outlier Detection (Year-wise)")
plt.xticks(rotation=45)
plt.show()


# -------------------------------
# 7. Heatmap (Correlation)
# -------------------------------
plt.figure(figsize=(10,6))
sns.heatmap(df[years].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Between Years")
plt.show()


# -------------------------------
# 8. Bubble Scatter Plot
# -------------------------------
plt.figure(figsize=(8,5))
plt.scatter(df["1980"], df["1989"], s=df["Total"]/50, alpha=0.5)
plt.title("1980 vs 1989 Immigration (Bubble Plot)")
plt.xlabel("1980")
plt.ylabel("1989")
plt.grid()
plt.show()


# -------------------------------
# 9. Ranking (Horizontal Bar)
# -------------------------------
plt.figure(figsize=(10,6))
plt.barh(df_sorted["Country"], df_sorted["Total"])
plt.title("Country Ranking by Immigration")
plt.xlabel("Total Immigration")
plt.ylabel("Country")
plt.grid()
plt.show()


# -------------------------------
# 10. Seaborn Trend (All Countries)
# -------------------------------
plt.figure(figsize=(12,6))
sns.lineplot(data=df.set_index("Country")[years].T)
plt.title("Immigration Trends of All Countries")
plt.xlabel("Year")
plt.ylabel("Immigrants")
plt.xticks(rotation=45)
plt.grid()
plt.show()