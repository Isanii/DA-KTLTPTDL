from flask import Blueprint, render_template, request, jsonify
from app.services.search_service import SearchService
from app.services.analytics_service import AnalyticsService
from app.models.product import Product

home_bp = Blueprint('home', __name__)

@home_bp.route('/')
def index():
    # Get trending products (for example, products with highest views or recent)
    # For now, we'll get some recent products
    trending_products = Product.query.order_by(Product.created_at.desc()).limit(8).all()

    # Get analytics data for dashboard
    analytics_service = AnalyticsService()
    stats = analytics_service.get_general_stats()

    return render_template('home/index.html',
                         trending_products=trending_products,
                         stats=stats)

@home_bp.route('/search-suggestions')
def search_suggestions():
    query = request.args.get('q', '')
    if len(query) < 2:
        return jsonify([])

    search_service = SearchService()
    suggestions = search_service.get_search_suggestions(query, limit=5)
    return jsonify(suggestions)