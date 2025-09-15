import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "http://quotes.toscrape.com"
quotes = []
authors_info = {}

def get_author_info(author_url):
    res = requests.get(BASE_URL + author_url)
    soup = BeautifulSoup(res.text, "html.parser")
    fullname = soup.find("h3", class_="author-title").text.strip()
    born_date = soup.find("span", class_="author-born-date").text.strip()
    born_location = soup.find("span", class_="author-born-location").text.strip()
    description = soup.find("div", class_="author-description").text.strip()
    return {
        "fullname": fullname,
        "born_date": born_date,
        "born_location": born_location,
        "description": description
    }

def scrape_quotes():
    page = 1
    while True:
        url = f"{BASE_URL}/page/{page}/"
        res = requests.get(url)
        if "No quotes found!" in res.text:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        for quote_tag in soup.select(".quote"):
            text = quote_tag.select_one(".text").text
            author = quote_tag.select_one(".author").text
            tags = [tag.text for tag in quote_tag.select(".tags .tag")]
            author_url = quote_tag.select_one("a")["href"]

            quotes.append({
                "quote": text,
                "author": author,
                "tags": tags
            })

            if author not in authors_info:
                authors_info[author] = get_author_info(author_url)

        page += 1

    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)

    with open("authors.json", "w", encoding="utf-8") as f:
        json.dump(list(authors_info.values()), f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    scrape_quotes()
