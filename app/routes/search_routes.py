from flask import Blueprint, render_template, request, jsonify
from app.services.search_service import SearchService

search_bp = Blueprint('search', __name__)

@search_bp.route('/')
def search():
    query = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    search_service = SearchService()
    results = search_service.search_products(query, page=page, per_page=per_page)

    return render_template('search/results.html',
                         query=query,
                         results=results)

@search_bp.route('/suggestions')
def search_suggestions():
    query = request.args.get('q', '')
    search_service = SearchService()
    suggestions = search_service.get_search_suggestions(query, limit=5)
    return jsonify(suggestions)