import time
from typing import Any, Optional


class TTLCache:
    def __init__(self, ttl: int = 300):
        self._store: dict = {}
        self.ttl = ttl

    def get(self, key: str) -> Optional[Any]:
        if key in self._store:
            value, ts = self._store[key]
            if time.time() - ts < self.ttl:
                return value
            del self._store[key]
        return None

    def set(self, key: str, value: Any) -> None:
        self._store[key] = (value, time.time())

    def clear(self) -> None:
        self._store.clear()
