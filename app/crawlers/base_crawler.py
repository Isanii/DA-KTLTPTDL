import requests
from abc import ABC, abstractmethod
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional
from app.extensions.db import db
from app.models.source import Source
from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.repositories.source_repository import SourceRepository
import time
import logging

logger = logging.getLogger(__name__)

class BaseCrawler(ABC):
    def __init__(self, source_name: str, base_url: str, delay: float = 1.0):
        self.source_name = source_name
        self.base_url = base_url
        self.delay = delay
        self.session = requests.Session()
        self.product_repo = ProductRepository()
        self.source_repo = SourceRepository()
        self.source = self._get_or_create_source()

    def _get_or_create_source(self) -> Source:
        sources = self.source_repo.filter_by(source_name=self.source_name)
        source = sources[0] if sources else None
        if not source:
            source = self.source_repo.create(
                source_name=self.source_name,
                base_url=self.base_url
            )
        return source

    @abstractmethod
    def fetch_page(self, page: int) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def parse_product(self, item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        pass

    def crawl_range(self, start_page: int = 1, max_pages: int = 10, max_workers: int = 5) -> int:
        """Crawl a range of pages and save products."""
        total_saved = 0
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_page = {
                executor.submit(self.fetch_page, page): page
                for page in range(start_page, start_page + max_pages)
            }
            for future in as_completed(future_to_page):
                page = future_to_page[future]
                try:
                    products = future.result()
                    if products:
                        saved = self._process_products(products)
                        total_saved += saved
                        logger.info(f"Page {page}: processed {len(products)} products, saved {saved}")
                    else:
                        logger.warning(f"Page {page}: no products found")
                except Exception as e:
                    logger.error(f"Error crawling page {page}: {e}")
                # Respectful delay
                time.sleep(self.delay)
        return total_saved

    def _process_products(self, items: List[Dict[str, Any]]) -> int:
        saved_count = 0
        for item in items:
            try:
                parsed = self.parse_product(item)
                if parsed:
                    # Check if product already exists by product_url
                    existing = self.product_repo.filter_by(product_url=parsed.get('product_url'))
                    if existing:
                        # Update existing product
                        self.product_repo.update(existing[0].product_id, **parsed)
                    else:
                        # Create new product
                        self.product_repo.create(**parsed)
                    saved_count += 1
            except Exception as e:
                logger.error(f"Error processing product {item.get('title', 'Unknown')}: {e}")
        return saved_count

    def run(self, start_page: int = 1, max_pages: int = 10, max_workers: int = 5):
        """Run the crawler."""
        logger.info(f"Starting crawl for {self.source_name}")
        total = self.crawl_range(start_page, max_pages, max_workers)
        logger.info(f"Crawl completed for {self.source_name}. Total products processed: {total}")
        return total