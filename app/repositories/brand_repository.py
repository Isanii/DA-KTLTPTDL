from app.repositories.base_repository import BaseRepository
from app.models.brand import Brand

class BrandRepository(BaseRepository):
    def __init__(self):
        super().__init__(Brand)