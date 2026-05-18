from flask import Blueprint, render_template, jsonify
from app.services.analytics_service import AnalyticsService

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/')
def analytics_index():
    analytics_service = AnalyticsService()
    stats = analytics_service.get_general_stats()
    top_performing = analytics_service.get_top_performing_products(limit=5)
    best_value = analytics_service.get_best_value_products(limit=5)
    price_trends = analytics_service.get_price_trends(days=30)

    return render_template('analytics/index.html',
                         stats=stats,
                         top_performing=top_performing,
                         best_value=best_value,
                         price_trends=price_trends)

@analytics_bp.route('/api/stats')
def api_stats():
    analytics_service = AnalyticsService()
    stats = analytics_service.get_general_stats()
    return jsonify(stats)

@analytics_bp.route('/api/top-performing')
def api_top_performing():
    analytics_service = AnalyticsService()
    top_performing = analytics_service.get_top_performing_products(limit=10)
    # Format for JSON
    results = []
    for item in top_performing:
        product = item['product']
        results.append({
            'id': product.product_id,
            'name': product.product_name,
            'benchmark_score': item['benchmark_score'],
            'fps_1080p': item['fps_1080p'],
            'fps_1440p': item['fps_1440p'],
            'fps_4k': item['fps_4k'],
            'price': product.current_price
        })
    return jsonify(results)

@analytics_bp.route('/api/best-value')
def api_best_value():
    analytics_service = AnalyticsService()
    best_value = analytics_service.get_best_value_products(limit=10)
    results = []
    for item in best_value:
        product = item['product']
        results.append({
            'id': product.product_id,
            'name': product.product_name,
            'benchmark_score': item['benchmark_score'],
            'price': item['current_price'],
            'value_score': item['value_score']
        })
    return jsonify(results)