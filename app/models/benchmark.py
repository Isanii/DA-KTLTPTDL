from app.extensions.db import db
from datetime import datetime

class Benchmark(db.Model):
    __tablename__ = "benchmarks"

    benchmark_id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("products.product_id"), nullable=False)
    benchmark_score = db.Column(db.Float)
    fps_1080p = db.Column(db.Float)
    fps_1440p = db.Column(db.Float)
    fps_4k = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Benchmark {self.benchmark_id}>'