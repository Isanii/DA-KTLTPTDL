from app.models.product import Product
from app.models.source import Source
from app.models.category import Category
from app.models.brand import Brand
from app.extensions.db import db
from sqlalchemy import func, desc
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class AnalyticsService:
    def get_general_stats(self):
        """
        Get general statistics for the dashboard.
        """
        try:
            total_products = Product.query.count()
            total_sources = Source.query.count()
            total_categories = Category.query.count()
            total_brands = Brand.query.count()

            # Average price
            avg_price_result = db.session.query(func.avg(Product.current_price)).filter(
                Product.current_price.isnot(None)
            ).scalar()
            avg_price = float(avg_price_result) if avg_price_result else 0

            # Products by category
            products_by_category = db.session.query(
                Category.category_name,
                func.count(Product.product_id)
            ).join(Product).group_by(Category.category_name).all()

            # Products by brand (top 10)
            products_by_brand = db.session.query(
                Brand.brand_name,
                func.count(Product.product_id)
            ).join(Product).group_by(Brand.brand_name).order_by(
                desc(func.count(Product.product_id))
            ).limit(10).all()

            # Recent products (last 7 days)
            week_ago = datetime.utcnow() - timedelta(days=7)
            recent_products = Product.query.filter(
                Product.created_at >= week_ago
            ).count()

            return {
                'total_products': total_products,
                'total_sources': total_sources,
                'total_categories': total_categories,
                'total_brands': total_brands,
                'avg_price': round(avg_price, 2),
                'products_by_category': dict(products_by_category),
                'products_by_brand': dict(products_by_brand),
                'recent_products': recent_products
            }
        except Exception as e:
            logger.error(f"Error getting general stats: {e}")
            return {
                'total_products': 0,
                'total_sources': 0,
                'total_categories': 0,
                'total_brands': 0,
                'avg_price': 0,
                'products_by_category': {},
                'products_by_brand': {},
                'recent_products': 0
            }

    def get_price_trends(self, days=30):
        """
        Get price trends over time (simplified version).
        In a real app, this would query price history data.
        """
        # Placeholder implementation
        return {
            'labels': [],
            'datasets': []
        }

    def get_top_performing_products(self, limit=10):
        """
        Get top performing products based on benchmark scores.
        """
        try:
            from app.models.benchmark import Benchmark
            top_products = db.session.query(Product, Benchmark)\
                .join(Benchmark)\
                .filter(Benchmark.benchmark_score.isnot(None))\
                .order_by(desc(Benchmark.benchmark_score))\
                .limit(limit).all()

            results = []
            for product, benchmark in top_products:
                results.append({
                    'product': product,
                    'benchmark_score': benchmark.benchmark_score,
                    'fps_1080p': benchmark.fps_1080p,
                    'fps_1440p': benchmark.fps_1440p,
                    'fps_4k': benchmark.fps_4k
                })
            return results
        except Exception as e:
            logger.error(f"Error getting top performing products: {e}")
            return []

    def get_best_value_products(self, limit=10):
        """
        Get best value products (performance/price ratio).
        """
        try:
            from app.models.benchmark import Benchmark
            # This is a simplified calculation - in practice you'd want to do this more efficiently
            products_with_benchmark = db.session.query(Product, Benchmark)\
                .join(Benchmark)\
                .filter(
                    Benchmark.benchmark_score.isnot(None),
                    Product.current_price > 0
                )\
                .all()

            # Calculate value score and sort
            products_with_value = []
            for product, benchmark in products_with_benchmark:
                value_score = benchmark.benchmark_score / product.current_price
                products_with_value.append({
                    'product': product,
                    'benchmark_score': benchmark.benchmark_score,
                    'current_price': product.current_price,
                    'value_score': value_score
                })

            # Sort by value score descending
            products_with_value.sort(key=lambda x: x['value_score'], reverse=True)
            return products_with_value[:limit]
        except Exception as e:
            logger.error(f"Error getting best value products: {e}")
            return []