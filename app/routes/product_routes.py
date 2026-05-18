from flask import Blueprint, render_template, request, jsonify, abort
from app.models.product import Product
from app.models.category import Category
from app.models.brand import Brand
from app.services.search_service import SearchService
from app.services.analytics_service import AnalyticsService

product_bp = Blueprint('product', __name__)

@product_bp.route('/')
def product_list():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    category_id = request.args.get('category_id', type=int)
    brand_id = request.args.get('brand_id', type=int)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    sort_by = request.args.get('sort_by', 'name')
    order = request.args.get('order', 'asc')

    # Build query
    query = Product.query

    # Filter by category
    if category_id:
        query = query.filter_by(category_id=category_id)

    # Filter by brand
    if brand_id:
        query = query.filter_by(brand_id=brand_id)

    # Filter by price range
    if min_price is not None:
        query = query.filter(Product.current_price >= min_price)
    if max_price is not None:
        query = query.filter(Product.current_price <= max_price)

    # Sorting
    if sort_by == 'price':
        if order == 'asc':
            query = query.order_by(Product.current_price.asc())
        else:
            query = query.order_by(Product.current_price.desc())
    elif sort_by == 'name':
        if order == 'asc':
            query = query.order_by(Product.product_name.asc())
        else:
            query = query.order_by(Product.product_name.desc())
    elif sort_by == 'newest':
        if order == 'asc':
            query = query.order_by(Product.created_at.asc())
        else:
            query = query.order_by(Product.created_at.desc())
    else:
        # Default sort by name ascending
        query = query.order_by(Product.product_name.asc())

    # Paginate
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    products = pagination.items

    # Get categories and brands for filter sidebar
    categories = Category.query.order_by(Category.category_name).all()
    brands = Brand.query.order_by(Brand.brand_name).all()

    return render_template('product/list.html',
                         products=products,
                         pagination=pagination,
                         categories=categories,
                         brands=brands,
                         selected_category=category_id,
                         selected_brand=brand_id,
                         min_price=min_price,
                         max_price=max_price,
                         sort_by=sort_by,
                         order=order)

@product_bp.route('/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product/detail.html', product=product)

@product_bp.route('/api/products')
def api_products():
    # API endpoint for getting products (used by AJAX, etc.)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    search_query = request.args.get('q', '')

    query = Product.query
    if search_query:
        # Simple search on product name (can be improved with full-text search)
        query = query.filter(Product.product_name.ilike(f'%{search_query}%'))

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    products = [{
        'id': p.product_id,
        'name': p.product_name,
        'price': p.current_price,
        'image_url': p.image_url,
        'product_url': p.product_url,
        'brand': p.brand.brand_name if p.brand else None,
        'category': p.category.category_name if p.category else None
    } for p in pagination.items]

    return jsonify({
        'products': products,
        'total': pagination.total,
        'page': pagination.page,
        'pages': pagination.pages,
        'per_page': pagination.per_page
    })