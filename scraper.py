

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from urllib.parse import urljoin
import time

BASE_URL = "https://books.toscrape.com/"
books_data = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

page_url = BASE_URL

while page_url:

    print("Scraping:", page_url)

    response = requests.get(
        page_url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.select_one(
            ".price_color"
        ).get_text(strip=True)

        availability = book.select_one(
            ".availability"
        ).get_text(strip=True)

        rating_word = book.select_one(
            ".star-rating"
        )["class"][1]

        rating = rating_map[rating_word]

        book_url = urljoin(
            page_url,
            book.h3.a["href"]
        )

        books_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Book_URL": book_url
        })

    next_button = soup.select_one("li.next a")

    if next_button:
        page_url = urljoin(
            page_url,
            next_button["href"]
        )
        time.sleep(0.5)
    else:
        page_url = None

os.makedirs("dataset", exist_ok=True)

df = pd.DataFrame(books_data)

df.to_csv(
    "dataset/books_dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nScraping completed!")
print("Total books collected:", len(df))
print("\nDataset Preview:")
print(df.head())
