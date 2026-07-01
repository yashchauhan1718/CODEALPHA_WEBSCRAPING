import requests
from bs4 import BeautifulSoup

# Target URL
url = 'https://quotes.toscrape.com'

# Send a request to the website
response = requests.get(url)

# Parse the HTML content
soup = BeautifulSoup(response.text, 'html.parser')

# Extract and print the first quote
quote = soup.find('span', class_='text').text
print(f"Scraping test successful! First quote found: {quote}")