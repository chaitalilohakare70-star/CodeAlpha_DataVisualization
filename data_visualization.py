import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("cleaned_books_data.csv")

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

df = df.dropna(subset=["Price", "Rating"])

os.makedirs("visualizations", exist_ok=True)

sns.set_style("whitegrid")

plt.figure(figsize=(10, 6))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Book Price Distribution")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/book_price_distribution.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution")
plt.xlabel("Book Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/book_rating_distribution.png")
plt.show()

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="Price", y="Rating")
plt.title("Book Price vs Rating")
plt.xlabel("Book Price (£)")
plt.ylabel("Book Rating")
plt.tight_layout()
plt.savefig("visualizations/book_price_vs_rating.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Availability")
plt.title("Book Availability Analysis")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("visualizations/book_availability.png")
plt.show()

print("Data Visualization Completed Successfully!")
print("Total Books Analyzed:", len(df))
print("All charts saved in the visualizations folder.")
