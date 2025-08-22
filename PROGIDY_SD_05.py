import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website to scrape (Free test site)
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)
response.raise_for_status()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Store data
titles, prices, ratings = [], [], []

# Extract book info
for book in soup.find_all("article", class_="product_pod"):
    # Title
    title = book.h3.a["title"]
    titles.append(title)

    # Price
    price = book.find("p", class_="price_color").text.strip()
    prices.append(price)

    # Rating
    rating = book.find("p")["class"][1] if len(book.find("p")["class"]) > 1 else "Not Rated"
    ratings.append(rating)

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings
})

# Save CSV
df.to_csv("ScrapedBooks.csv", index=False, encoding="utf-8")

print("✅ Scraping complete! Data saved in ScrapedBooks.csv")