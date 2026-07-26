import requests
import json
from bs4 import BeautifulSoup

# Replace with your exact GitHub handle
USERNAME = "kayshamotiani2007"

def fetch():
    url = f"https://github.com/users/{USERNAME}/contributions"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')
    
    days = []
    for td in soup.find_all('td', class_='ContributionCalendar-day'):
        date = td.get('data-date')
        level = td.get('data-level', '0')
        if date:
            days.append({'date': date, 'level': int(level)})
            
    with open('data/contributions.json', 'w') as f:
        json.dump(days, f, indent=2)
    print(f"Fetched {len(days)} contribution days successfully into data/contributions.json!")

if __name__ == "__main__":
    fetch()