from app.extensions.db import db

class Source(db.Model):
    __tablename__ = "sources"

    source_id = db.Column(db.Integer, primary_key=True)

    source_name = db.Column(db.String(100), nullable=False)

    base_url = db.Column(db.String(255))

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )