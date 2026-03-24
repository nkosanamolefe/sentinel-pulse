import requests
from bs4 import BeautifulSoup
from .base_scraper import BaseNewsScraper

class News24Scraper(BaseNewsScraper):
    def __init__(self):
        super().__init__(source_name="News24", base_url="https://www.news24.com")

    def scrape_latest(self):
        articles = []
        response = requests.get(self.base_url)
        soup = BeautifulSoup(response.content, 'html.parser')

        # Logic to find headlines (example selector)
        for link in soup.find_all('a', class_='article-item__link')[:10]:
            title = link.get_text()
            href = link.get('href')
            
            # Follow link to get body (simplified)
            # Full implementation would need a nested request here
            formatted = self.format_article(headline=title, body="...", url=href)
            articles.append(formatted)
            
        return articles