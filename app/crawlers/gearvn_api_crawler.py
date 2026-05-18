import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging
from datetime import datetime, timezone
from app.crawlers.base_crawler import BaseCrawler
from app.extensions.db import db
from app.models.source import Source
from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.repositories.source_repository import SourceRepository

logger = logging.getLogger(__name__)

class GearVNApiCrawler(BaseCrawler):
    """Crawler for GearVN API"""

    def __init__(self):
        super().__init__(
            source_name="GearVN API",
            base_url="https://gearvn.com",
            delay=0.5  # Be respectful to the API
        )

    def fetch_page(self, page: int) -> list:
        """Fetch a single page of products from GearVN API"""
        BASE_URL = (
            "https://gearvn.com/"
            "collections/vga-card-man-hinh/"
            "products.json"
        )

        HEADERS = {
            "User-Agent": (
                "Mozilla/5.0 "
                "(Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/136.0.0.0 Safari/537.36"
            )
        }

        LIMIT = 250

        try:
            response = requests.get(
                BASE_URL,
                params={
                    "page": page,
                    "limit": LIMIT
                },
                headers=HEADERS,
                timeout=30
            )

            if response.status_code != 200:
                logger.warning(f"Page {page} failed with status {response.status_code}")
                return []

            data = response.json()
            products = data.get("products", [])

            logger.info(f"Page {page}: fetched {len(products)} products")
            return products

        except Exception as e:
            logger.error(f"Error fetching page {page}: {e}")
            return []

    def parse_product(self, item: dict) -> dict:
        """Parse a product item from GearVN API into standardized format"""
        try:
            # Basic info
            product_name = item.get("title", "").strip()
            if not product_name:
                return None

            handle = item.get("handle", "")
            product_url = f"https://gearvn.com/products/{handle}"

            # Image
            image_url = ""
            image = item.get("image")
            if image:
                image_url = image.get("src", "")

            # Variant info (take first variant)
            variant = {}
            variants = item.get("variants", [])
            if len(variants) > 0:
                variant = variants[0]

            # Price parsing
            def clean_price(value):
                try:
                    if value is None:
                        return None
                    return float(value)
                except (ValueError, TypeError):
                    return None

            current_price = clean_price(variant.get("price"))
            compare_price = clean_price(variant.get("compare_at_price"))

            # Stock info
            available = item.get("available", False)
            stock_quantity = variant.get("inventory_quantity", 0)

            # Get or create brand and category
            brand_name = item.get("vendor", "Unknown")
            category_name = item.get("product_type", "Unknown")

            brand_id = self._get_or_create_brand(brand_name)
            category_id = self._get_or_create_category(category_name)

            # Build product data
            product_data = {
                "source_id": self.source.source_id,
                "product_name": product_name,
                "brand_id": brand_id,
                "category_id": category_id,
                "product_url": product_url,
                "image_url": image_url,
                "current_price": current_price,
                "compare_price": compare_price,
                "currency": "VND",
                "available": available,
                "stock_quantity": stock_quantity,
                "sku": variant.get("sku", ""),
                "tags": item.get("tags", ""),
                "body_html": item.get("body_html", ""),
                # created_at and updated_at are handled by the database server_default and onupdate
            }

            return product_data

        except Exception as e:
            logger.error(f"Error parsing product {item.get('title', 'Unknown')}: {e}")
            return None

    def _get_or_create_brand(self, brand_name: str) -> int:
        """Get or create a brand and return its ID"""
        from app.repositories.brand_repository import BrandRepository
        from app.models.brand import Brand

        brand_repo = BrandRepository()
        # Try to find existing brand
        existing_brands = brand_repo.filter_by(brand_name=brand_name)
        if existing_brands:
            return existing_brands[0].brand_id

        # Create new brand
        brand = brand_repo.create(brand_name=brand_name)
        return brand.brand_id

    def _get_or_create_category(self, category_name: str) -> int:
        """Get or create a category and return its ID"""
        from app.repositories.category_repository import CategoryRepository
        from app.models.category import Category

        category_repo = CategoryRepository()
        # Try to find existing category
        existing_categories = category_repo.filter_by(category_name=category_name)
        if existing_categories:
            return existing_categories[0].category_id

        # Create new category
        category = category_repo.create(category_name=category_name)
        return category.category_id

def crawl_gearvn_gpu_api():
    """Main function to run the GearVN crawler (backward compatibility)"""
    crawler = GearVNApiCrawler()
    total = crawler.run(start_page=1, max_pages=10, max_workers=5)
    logger.info(f"GearVN crawl completed. Total products processed: {total}")
    return total

if __name__ == "__main__":
    # Configure logging for standalone execution
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    from app import create_app
    app = create_app()
    with app.app_context():
        crawl_gearvn_gpu_api()