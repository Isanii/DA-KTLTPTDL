from app.repositories.base_repository import BaseRepository
from app.models.benchmark import Benchmark

class BenchmarkRepository(BaseRepository):
    def __init__(self):
        super().__init__(Benchmark)