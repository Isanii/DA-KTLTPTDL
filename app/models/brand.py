from app.extensions.db import db

class Brand(db.Model):
    __tablename__ = "brands"

    brand_id = db.Column(db.Integer, primary_key=True)
    brand_name = db.Column(db.String(100), nullable=False, unique=True)

    def __repr__(self):
        return f'<Brand {self.brand_name}>'