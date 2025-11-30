"""
Web Scraper using Beautiful Soup
This program scrapes quotes from quotes.toscrape.com
"""

import requests
from bs4 import BeautifulSoup

def scrape_quotes(num_pages=2):
    """
    Scrape quotes from quotes.toscrape.com
    
    Args:
        num_pages: Number of pages to scrape (default: 2)
    """
    base_url = "http://quotes.toscrape.com/page/{}/"
    all_quotes = []
    
    print("Starting web scraping...\n")
    print("="*60)
    
    for page in range(1, num_pages + 1):
        url = base_url.format(page)
        print(f"\nScraping page {page}: {url}")
        
        try:
            # Send GET request to the website
            response = requests.get(url)
            response.raise_for_status()  # Check if request was successful
            
            # Parse the HTML content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all quote containers
            quotes = soup.find_all('div', class_='quote')
            
            print(f"Found {len(quotes)} quotes on page {page}\n")
            
            # Extract data from each quote
            for i, quote in enumerate(quotes, 1):
                # Extract quote text
                text = quote.find('span', class_='text').text
                
                # Extract author
                author = quote.find('small', class_='author').text
                
                # Extract tags
                tags = [tag.text for tag in quote.find_all('a', class_='tag')]
                
                quote_data = {
                    'text': text,
                    'author': author,
                    'tags': tags
                }
                
                all_quotes.append(quote_data)
                
                # Display the scraped data
                print(f"Quote {i}:")
                print(f"  Text: {text}")
                print(f"  Author: {author}")
                print(f"  Tags: {', '.join(tags)}")
                print("-" * 60)
        
        except requests.exceptions.RequestException as e:
            print(f"Error scraping page {page}: {e}")
            continue
    
    return all_quotes


def scrape_authors(num_authors=5):
    """
    Scrape author information from the quotes website
    """
    url = "http://quotes.toscrape.com/"
    
    print("\n" + "="*60)
    print("Scraping Author Information")
    print("="*60 + "\n")
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all author links
        author_links = soup.find_all('small', class_='author')
        
        authors_scraped = 0
        for author_tag in author_links[:num_authors]:
            author_name = author_tag.text
            # Find the about link for this author
            about_link = author_tag.find_next_sibling('a')
            
            if about_link:
                author_url = "http://quotes.toscrape.com" + about_link['href']
                print(f"Author: {author_name}")
                print(f"Profile URL: {author_url}")
                print("-" * 60)
                authors_scraped += 1
        
        print(f"\nTotal authors found: {authors_scraped}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error scraping authors: {e}")


def main():
    """Main function to run the web scraper"""
    print("\n" + "="*60)
    print("WEB SCRAPER DEMONSTRATION")
    print("="*60)
    
    # Scrape quotes from 2 pages
    quotes = scrape_quotes(num_pages=2)
    
    # Display summary
    print("\n" + "="*60)
    print("SCRAPING SUMMARY")
    print("="*60)
    print(f"Total quotes scraped: {len(quotes)}")
    
    # Scrape author information
    scrape_authors(num_authors=5)
    
    print("\n" + "="*60)
    print("Web scraping completed successfully!")
    print("="*60)


if __name__ == "__main__":
    main()