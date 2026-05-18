from app.extensions.db import db

class ProductSpec(db.Model):
    __tablename__ = "product_specs"

    spec_id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("products.product_id"), nullable=False)
    spec_key = db.Column(db.String(100), nullable=False)
    spec_value = db.Column(db.Text)

    def __repr__(self):
        return f'<ProductSpec {self.spec_key}: {self.spec_value}>'