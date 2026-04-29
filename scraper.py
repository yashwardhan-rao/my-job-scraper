import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url)

all_data = []

if response.status_code == 200:
    print("Successfully connected!")

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")
    for q in quotes:
        item = {
            "text": q.find("span", class_="text").text,
            "author": q.find("small", class_="author").text,
            "tags": ", ".join([tag.text for tag in q.find_all("a", class_="tag")])
        }
        all_data.append(item)
        
    print(f"Total quotes saved: {len(all_data)}")
    df = pd.DataFrame(all_data)
    df.to_csv("data/quotes.csv", index=False)
    print("Data saved to CSV!")
else:
    print(f"Failed to connect. Error code: {response.status_code}")