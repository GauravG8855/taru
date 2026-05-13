import requests
from bs4 import BeautifulSoup

# URL for Assignment 28
url = "https://webscraper.io/test-sites/e-commerce/static"

# Even for test sites, it's good practice to include a User-Agent
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# In your screenshot, each product 'card' has the class 'thumbnail'
items = soup.select(".thumbnail")

print("Total Items Found:", len(items))

for item in items[:5]:
    # Extracting details based on the classes visible in your DevTools screenshot
    name = item.select_one(".title")
    price = item.select_one(".price")
    body = item.select_one(".description")
    reviews_count = item.select_one(".review-count")

    print("\n" + "-" * 60)

    if name:
        print("Product Name:", name.get_text(strip=True))

    if price:
        print("Price:", price.get_text(strip=True))

    if reviews_count:
        # Using this as the 'Rating' tag requested in your assignment
        print("Rating (Reviews):", reviews_count.get_text(strip=True))

    if body:
        print("Description:", body.get_text(strip=True))