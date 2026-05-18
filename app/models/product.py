from app.extensions.db import db
from datetime import datetime

class Product(db.Model):
    __tablename__ = "products"

    product_id = db.Column(db.Integer, primary_key=True)
    source_id = db.Column(db.Integer, db.ForeignKey("sources.source_id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("categories.category_id"), nullable=False)
    brand_id = db.Column(db.Integer, db.ForeignKey("brands.brand_id"), nullable=False)
    product_name = db.Column(db.Unicode(500), nullable=False)
    current_price = db.Column(db.Float)
    compare_price = db.Column(db.Float)
    currency = db.Column(db.String(10), default='USD')
    available = db.Column(db.Boolean, default=True)
    stock_quantity = db.Column(db.Integer)
    sku = db.Column(db.Unicode(200))
    tags = db.Column(db.UnicodeText())
    body_html = db.Column(db.UnicodeText())
    image_url = db.Column(db.Text)
    product_url = db.Column(db.String(1000), unique=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    # Relationships
    source = db.relationship("Source", backref="products")
    category = db.relationship("Category", backref="products")
    brand = db.relationship("Brand", backref="products")
    specs = db.relationship("ProductSpec", backref="product", lazy="dynamic", cascade="all, delete-orphan")
    price_history = db.relationship("PriceHistory", backref="product", lazy="dynamic", cascade="all, delete-orphan")
    benchmark = db.relationship("Benchmark", backref="product", uselist=False, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Product {self.product_name}>'