#!/usr/bin/env python
"""
Main crawler script to run all crawlers and save data to SQL Server
"""

import sys
import os
import logging
from app import create_app
from app.crawlers.gearvn_api_crawler import crawl_gearvn_gpu_api

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('crawler.log', encoding='utf-8')
        ]
    )

def main():
    """Main function to run all crawlers"""
    setup_logging()
    logger = logging.getLogger(__name__)

    logger.info("Starting crawler application...")

    # Create Flask app context
    app = create_app()

    with app.app_context():
        logger.info("Flask application context initialized")

        # Run GearVN crawler
        try:
            logger.info("Starting GearVN API crawler...")
            total_products = crawl_gearvn_gpu_api()
            logger.info(f"GearVN crawler completed. Processed {total_products} products.")
        except Exception as e:
            logger.error(f"Error running GearVN crawler: {e}", exc_info=True)
            return 1

        # TODO: Add other crawlers here as they are implemented
        # Example:
        # try:
        #     logger.info("Starting another crawler...")
        #     total = another_crawler()
        #     logger.info(f"Another crawler completed. Processed {total} products.")
        # except Exception as e:
        #     logger.error(f"Error running another crawler: {e}", exc_info=True)

    logger.info("All crawlers completed successfully.")
    return 0

if __name__ == "__main__":
    sys.exit(main())