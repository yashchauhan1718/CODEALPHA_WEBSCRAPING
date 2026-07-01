import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_multiple_pages():
    # Base URL of the website
    base_url = 'https://quotes.toscrape.com/page/'
    all_quotes = []

    # Loop through the first 3 pages
    for page_num in range(1, 4):
        print(f"Scraping page {page_num}...")
        
        # Get the page content
        response = requests.get(base_url + str(page_num))
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all containers that hold the quote data
        quotes = soup.find_all('div', class_='quote')
        
        for quote in quotes:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text
            all_quotes.append({'Quote': text, 'Author': author})

    # Save all data to a single CSV file
    df = pd.DataFrame(all_quotes)
    df.to_csv('all_quotes.csv', index=False)
    print("Success! Data saved to 'all_quotes.csv'.")

if __name__ == "__main__":
    scrape_multiple_pages()