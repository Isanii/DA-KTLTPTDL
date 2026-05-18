from flask import Blueprint, render_template, request, jsonify, abort
from app.models.product import Product
from app.services.compare_service import CompareService

compare_bp = Blueprint('compare', __name__)

@compare_bp.route('/')
def compare_index():
    return render_template('compare/index.html')

@compare_bp.route('/add/<int:product_id>')
def add_to_compare(product_id):
    # Add product to comparison list (stored in session for simplicity)
    # In a real app, you'd use a database or more robust session storage
    compare_list = request.cookies.get('compare_list', '')
    compare_ids = compare_list.split(',') if compare_list else []

    # Check if product already in list
    if str(product_id) not in compare_ids:
        compare_ids.append(str(product_id))

    # Limit to 4 products for comparison
    if len(compare_ids) > 4:
        compare_ids = compare_ids[-4:]  # Keep last 4

    # Update cookie
    resp = jsonify({'success': True, 'compare_count': len(compare_ids)})
    resp.set_cookie('compare_list', ','.join(compare_ids), max_age=60*60*24*30)  # 30 days
    return resp

@compare_bp.route('/remove/<int:product_id>')
def remove_from_compare(product_id):
    compare_list = request.cookies.get('compare_list', '')
    compare_ids = compare_list.split(',') if compare_list else []

    if str(product_id) in compare_ids:
        compare_ids.remove(str(product_id))

    resp = jsonify({'success': True, 'compare_count': len(compare_ids)})
    resp.set_cookie('compare_list', ','.join(compare_ids), max_age=60*60*24*30)
    return resp

@compare_bp.route('/clear')
def clear_compare():
    resp = jsonify({'success': True})
    resp.set_cookie('compare_list', '', expires=0)
    return resp

@compare_bp.route('/results')
def compare_results():
    compare_list = request.cookies.get('compare_list', '')
    compare_ids = compare_list.split(',') if compare_list else []

    products = []
    if compare_ids:
        # Convert to integers and filter valid IDs
        try:
            int_ids = [int(pid) for pid in compare_ids if pid.strip()]
            products = Product.query.filter(Product.product_id.in_(int_ids)).all() if int_ids else []
        except ValueError:
            products = []

    compare_service = CompareService()
    comparison_data = compare_service.prepare_comparison_data(products)

    return render_template('compare/results.html',
                         products=products,
                         comparison_data=comparison_data)

@compare_bp.route('/api/compare')
def api_compare():
    compare_list = request.cookies.get('compare_list', '')
    compare_ids = compare_list.split(',') if compare_list else []

    products = []
    if compare_ids:
        try:
            int_ids = [int(pid) for pid in compare_ids if pid.strip()]
            products = Product.query.filter(Product.product_id.in_(int_ids)).all() if int_ids else []
        except ValueError:
            products = []

    compare_service = CompareService()
    comparison_data = compare_service.prepare_comparison_data(products)

    return jsonify(comparison_data)