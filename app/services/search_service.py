from app.models.product import Product
from app.extensions.db import db
from sqlalchemy import or_

class SearchService:
    def search_products(self, query, page=1, per_page=20):
        """
        Search products by name, description, etc.
        Returns paginated results.
        """
        if not query or len(query.strip()) < 2:
            return Product.query.order_by(Product.product_id).paginate(page=page, per_page=per_page, error_out=False)

        search_term = f"%{query.strip()}%"
        # Search in product_name, body_html, tags, etc.
        results = Product.query.filter(
            or_(
                Product.product_name.ilike(search_term),
                Product.body_html.ilike(search_term),
                Product.tags.ilike(search_term)
            )
        ).order_by(Product.product_id).paginate(page=page, per_page=per_page, error_out=False)
        return results

    def get_search_suggestions(self, query, limit=5):
        """
        Get search suggestions based on product names.
        """
        if not query or len(query.strip()) < 2:
            return []

        search_term = f"%{query.strip()}%"
        suggestions = Product.query.with_entities(Product.product_name)\
            .filter(Product.product_name.ilike(search_term))\
            .limit(limit).all()
        return [s[0] for s in suggestions]

    def get_trending_searches(self, limit=10):
        """
        Get trending search terms (placeholder - could be based on search history).
        """
        # For now, return some popular product names
        popular = Product.query.with_entities(Product.product_name)\
            .order_by(Product.product_name)\
            .limit(limit).all()
        return [p[0] for p in popular]