import os
print(os.getcwd())
import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://quotes.toscrape.com"
url = base_url

einstein_quotes = []

while url:

    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text = q.find("span", class_="text").text
        author = q.find("small", class_="author").text

        if author == "Albert Einstein":
            print(text)
            einstein_quotes.append(text)

    # go to next page
    next_btn = soup.find("li", class_="next")
    if next_btn:
        url = base_url + next_btn.find("a")["href"]
    else:
        url = None

# save csv
with open("quotes_Einstein.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quotes"])
    for q in einstein_quotes:
        writer.writerow([q])

print("Saved to quotes_Einstein.csv")
