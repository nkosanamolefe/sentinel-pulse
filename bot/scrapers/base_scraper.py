import abc
from datetime import datetime
from typing import Dict, Optional

class BaseNewsScraper(abc.ABC):
    """
    Abstract Base Class for all South African News Scrapers.
    Ensures consistent data mapping for the MzansiPulse database.
    """

    def __init__(self, source_name: str, base_url: str):
        self.source_name = source_name
        self.base_url = base_url

    @abc.abstractmethod
    def scrape_latest(self) -> list[Dict]:
        """
        Each child class must implement its own scraping logic.
        Should return a list of dictionaries.
        """
        pass

    def format_article(self, 
                       headline: str, 
                       body: str, 
                       author: str = "Unknown", 
                       url: str = "", 
                       category: str = "General") -> Dict:
        """
        Standardizes the output format for the ingestion pipeline.
        """
        return {
            "source": self.source_name,
            "headline": headline.strip(),
            "body": body.strip(),
            "author": author if author else "Staff Reporter",
            "url": url,
            "category": category,
            "scraped_at": datetime.utcnow().isoformat(),
            "language": self.detect_language(headline)  # Placeholder for LangID
        }

    def detect_language(self, text: str) -> str:
        """
        Simple logic to flag if a headline is likely English, Afrikaans, or Zulu.
        This can be upgraded to use the 'langid' library later.
        """
        # For now, default to English; ML layer will refine this.
        return "en"