from app.repositories.base_repository import BaseRepository
from app.models.source import Source

class SourceRepository(BaseRepository):
    def __init__(self):
        super().__init__(Source)