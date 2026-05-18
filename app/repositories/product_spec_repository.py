from app.repositories.base_repository import BaseRepository
from app.models.product_spec import ProductSpec

class ProductSpecRepository(BaseRepository):
    def __init__(self):
        super().__init__(ProductSpec)