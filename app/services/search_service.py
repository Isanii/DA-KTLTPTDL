from app.models.product import Product
from app.extensions.db import db
from sqlalchemy import or_
from app.models.brand import Brand
from app.models.category import Category

class SearchService:
    def search_products(self, query, page=1, per_page=20):
        """
        Search products by name, description, etc.
        Returns paginated results with better relevance ranking.
        Excludes tags from search to avoid false positives from internal IDs.
        """
        if not query:
            # If query is empty, return all products
            return Product.query.order_by(Product.product_id).paginate(page=page, per_page=per_page, error_out=False)

        search_term = f"%{query.strip()}%"
        exact_term = query.strip()

        # Search in product_name, body_html, brand name, and category name
        # Exclude tags to avoid matching internal IDs like "id_nhanh:16836615"
        # with relevance scoring: exact match > starts with > contains
        results = Product.query\
            .outerjoin(Brand, Product.brand_id == Brand.brand_id)\
            .outerjoin(Category, Product.category_id == Category.category_id)\
            .filter(
                or_(
                    Product.product_name.ilike(search_term),
                    Product.body_html.ilike(search_term),
                    Brand.brand_name.ilike(search_term),
                    Category.category_name.ilike(search_term)
                )
            )\
            .order_by(
                # Exact match first (highest priority)
                db.case(
                    (Product.product_name == exact_term, 0),
                    (Brand.brand_name == exact_term, 1),
                    (Category.category_name == exact_term, 2),
                    # Starts with second
                    (Product.product_name.ilike(exact_term + '%'), 3),
                    (Brand.brand_name.ilike(exact_term + '%'), 4),
                    (Category.category_name.ilike(exact_term + '%'), 5),
                    # Contains third (lowest priority)
                    else_=6
                ),
                Product.product_name  # Then sort by name for consistency
            )\
            .paginate(page=page, per_page=per_page, error_out=False)
        return results

    def get_search_suggestions(self, query, limit=5):
        """
        Get search suggestions based on product names, brand names, and category names.
        """
        if not query:
            return []

        search_term = f"%{query.strip()}%"
        exact_term = query.strip()

        # Get suggestions from product names, brand names, and category names
        # with relevance scoring
        product_suggestions = Product.query\
            .with_entities(Product.product_name)\
            .filter(Product.product_name.ilike(search_term))\
            .limit(limit)\
            .all()

        brand_suggestions = Brand.query\
            .with_entities(Brand.brand_name)\
            .filter(Brand.brand_name.ilike(search_term))\
            .limit(limit)\
            .all()

        category_suggestions = Category.query\
            .with_entities(Category.category_name)\
            .filter(Category.category_name.ilike(search_term))\
            .limit(limit)\
            .all()

        # Combine and prioritize suggestions
        all_suggestions = []

        # Add exact matches first
        for s in product_suggestions:
            if s[0] == exact_term:
                all_suggestions.append(s[0])
        for s in brand_suggestions:
            if s[0] == exact_term:
                all_suggestions.append(s[0])
        for s in category_suggestions:
            if s[0] == exact_term:
                all_suggestions.append(s[0])

        # Add starts with
        for s in product_suggestions:
            if s[0].lower().startswith(exact_term.lower()) and s[0] != exact_term:
                if s[0] not in all_suggestions:
                    all_suggestions.append(s[0])
        for s in brand_suggestions:
            if s[0].lower().startswith(exact_term.lower()) and s[0] != exact_term:
                if s[0] not in all_suggestions:
                    all_suggestions.append(s[0])
        for s in category_suggestions:
            if s[0].lower().startswith(exact_term.lower()) and s[0] != exact_term:
                if s[0] not in all_suggestions:
                    all_suggestions.append(s[0])

        # Add contains
        for s in product_suggestions:
            if exact_term.lower() in s[0].lower() and s[0] not in all_suggestions:
                all_suggestions.append(s[0])
        for s in brand_suggestions:
            if exact_term.lower() in s[0].lower() and s[0] not in all_suggestions:
                all_suggestions.append(s[0])
        for s in category_suggestions:
            if exact_term.lower() in s[0].lower() and s[0] not in all_suggestions:
                all_suggestions.append(s[0])

        # Limit to requested number
        return all_suggestions[:limit]

    def get_trending_searches(self, limit=10):
        """
        Get trending search terms (placeholder - could be based on search history).
        """
        # For now, return some popular product names
        popular = Product.query.with_entities(Product.product_name)\
            .order_by(Product.product_name)\
            .limit(limit).all()
        return [p[0] for p in popular]