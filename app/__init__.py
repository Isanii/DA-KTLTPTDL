from flask import Flask
from app.config import Config
from app.extensions.db import db
from app.scheduler import init_scheduler

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # Register blueprints
    from app.routes.home_routes import home_bp
    from app.routes.product_routes import product_bp
    from app.routes.search_routes import search_bp
    from app.routes.compare_routes import compare_bp
    from app.routes.analytics_routes import analytics_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(product_bp, url_prefix='/products')
    app.register_blueprint(search_bp, url_prefix='/search')
    app.register_blueprint(compare_bp, url_prefix='/compare')
    app.register_blueprint(analytics_bp, url_prefix='/analytics')

    # Custom Jinja filter for formatting prices with thousand separators
    @app.template_filter('format_price')
    def format_price_filter(value):
        if value is None:
            return ""
        try:
            # Convert to float first to handle string or other types, then format as integer
            return "{:,.0f}".format(float(value))
        except (ValueError, TypeError):
            return str(value)  # fallback

    with app.app_context():
        db.create_all()

    # Initialize scheduler
    init_scheduler(app)

    return app