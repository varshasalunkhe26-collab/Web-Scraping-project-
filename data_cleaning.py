import pandas as pd
import os

def clean_data():
    input_file = "dataset/books_dataset.csv"

    print("Starting data cleaning...")

    df = pd.read_csv(input_file)

    print("Original Dataset:", len(df))

    df = df.drop_duplicates()
    df = df.dropna(subset=["Title", "Price"])

    df["Price"] = (
        df["Price"].astype(str)
        .str.replace("£", "", regex=False)
        .str.replace("Â", "", regex=False)
        .astype(float)
    )

    df["Availability"] = df["Availability"].astype(str).str.strip()

    df.to_csv(
        "dataset/cleaned_books_dataset.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Data Cleaning Completed!")
    print("Cleaned Records:", len(df))
    print(df.head())

if __name__ == "__main__":
    clean_data()
