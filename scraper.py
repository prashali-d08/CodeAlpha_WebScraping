import pandas as pd
import requests
from bs4 import BeautifulSoup

rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
scraped_data = []

for page in range(1, 6):
  url = f"https://books.toscrape.com/catalogue/page-{page}.html"
  response = requests.get(url)
  response.raise_for_status()

  soup = BeautifulSoup(response.text, "html.parser")
  books = soup.select("article.product_pod")

  for book in books:
    title = book.h3.a["title"].strip()
    price = book.select_one("p.price_color").text.strip()
    availability = book.select_one("p.instock.availability").text.strip()

    rating_classes = book.select_one("p.star-rating").get("class", [])
    rating_word = next((c for c in rating_classes if c in rating_map), None)
    rating = rating_map.get(rating_word)

    scraped_data.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Availability": availability,
        "Page": page,
    })

df = pd.DataFrame(scraped_data)
print(df.head(10))
print(f"\nTotal books scraped: {len(df)}")

df.to_csv("books_scraped.csv", index=False)
print("Saved data to books_scraped.csv")