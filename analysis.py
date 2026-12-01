
import pandas as pd

df = pd.read_csv("dataset/cleaned_books_dataset.csv")

print("BOOK DATASET ANALYSIS")
print("---------------------")

print("Total Books:", len(df))
print("Average Price:", round(df["Price"].mean(), 2))
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())

print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nAvailability:")
print(df["Availability"].value_counts())
