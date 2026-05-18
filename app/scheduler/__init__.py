from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
import atexit
import logging
from flask import current_app

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()

def run_gearvn_crawler():
    """Job to run the GearVN crawler."""
    with current_app.app_context():
        logger.info("Starting scheduled GearVN crawler job")
        try:
            from app.crawlers.gearvn_api_crawler import crawl_gearvn_gpu_api
            total = crawl_gearvn_gpu_api()
            logger.info(f"Scheduled GearVN crawler job completed. Total products processed: {total}")
        except Exception as e:
            logger.error(f"Error in scheduled GearVN crawler job: {e}")

def init_scheduler(app):
    """Initialize the scheduler and add jobs."""
    # Only start the scheduler if it's not already running (to avoid issues in debug mode)
    if not scheduler.running:
        # Add the GearVN crawler job to run every 6 hours
        scheduler.add_job(
            func=run_gearvn_crawler,
            trigger=IntervalTrigger(hours=6),
            id='gearvn_crawler_job',
            name='Crawl GearVN every 6 hours',
            replace_existing=True
        )
        scheduler.start()
        logger.info("Scheduler started")

        # Shut down the scheduler when exiting the app
        atexit.register(lambda: scheduler.shutdown())