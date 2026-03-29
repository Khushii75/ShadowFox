import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

quotes = soup.find_all('div', class_='quote')

with open("quotes.csv", "w", newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author"])  # header

    for q in quotes:
        text = q.find('span', class_='text').text
        author = q.find('small', class_='author').text

        writer.writerow([text, author])

print("✅ Data saved to quotes.csv")