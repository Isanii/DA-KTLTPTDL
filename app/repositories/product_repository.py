from app.repositories.base_repository import BaseRepository
from app.models.product import Product

class ProductRepository(BaseRepository):
    def __init__(self):
        super().__init__(Product)

    # Add any product-specific methods here if needed
    def get_by_name(self, name):
        return self.filter_by(product_name=name).first()

    def get_by_url(self, product_url):
        return self.filter_by(product_url=product_url).first()