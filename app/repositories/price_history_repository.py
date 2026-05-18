from app.repositories.base_repository import BaseRepository
from app.models.price_history import PriceHistory

class PriceHistoryRepository(BaseRepository):
    def __init__(self):
        super().__init__(PriceHistory)