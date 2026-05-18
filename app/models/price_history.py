from app.extensions.db import db
from datetime import datetime

class PriceHistory(db.Model):
    __tablename__ = "price_history"

    history_id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("products.product_id"), nullable=False)
    old_price = db.Column(db.Float)
    new_price = db.Column(db.Float)
    changed_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<PriceHistory {self.history_id}>'