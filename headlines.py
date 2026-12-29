import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

# 1. Fetch the page and check it loaded
page = requests.get(URL, headers=headers, timeout=10)
if page.status_code != 200:
    print("Could not load the page. Status code:", page.status_code)
    raise SystemExit(1)

# 2. Find the headline tags
soup = BeautifulSoup(page.text, "html.parser")
items = soup.find_all("h2", attrs={"data-testid": "card-headline"})

# 3. Collect 5 headlines, skipping empty and repeated ones
headlines = []
for item in items:
    text = item.get_text(strip=True)
    if text and text not in headlines:
        headlines.append(text)
    if len(headlines) == 5:
        break

# 4. Print them, numbered
for number, headline in enumerate(headlines, 1):
    print(f"{number}. {headline}")

if len(headlines) < 5:
    print(f"Only {len(headlines)} headlines were found.")