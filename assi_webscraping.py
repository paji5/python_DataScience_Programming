# web scraping WAP to scrape and display the find 5 news headlines using regrets and beatifulsoup library



import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2", limit=5)

print("Top 5 News Headlines:")
for i, headline in enumerate(headlines, start=1):
    print(f"{i}. {headline.get_text().strip()}")
