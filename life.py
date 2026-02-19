import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://quotes.toscrape.com"
url = base_url

life_quotes = []

while url:

    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text = q.find("span", class_="text").text

        if "life" in text.lower():
            print(text)
            life_quotes.append(text)

    # go next page
    next_btn = soup.find("li", class_="next")
    if next_btn:
        url = base_url + next_btn.find("a")["href"]
    else:
        url = None

# save csv
with open("life_quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quotes"])
    for q in life_quotes:
        writer.writerow([q])

print("Saved to life_quotes.csv")
