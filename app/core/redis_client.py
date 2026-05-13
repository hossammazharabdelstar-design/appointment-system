import json
import re
import redis
from app.core.config import settings

class RedisClient:
    def __init__(self):
        self.client = redis.from_url(settings.REDIS_URL, decode_responses=True)

    def get(self, key: str):
        value = self.client.get(key)
        if value:
            return json.loads(value)
        return None

    def set(self, key: str, value, expire: int = 300):
        self.client.setex(key, expire, json.dumps(value, default=str))

    def delete_pattern(self, pattern: str):
        keys = self.client.keys(pattern)
        if keys:
            self.client.delete(*keys)

redis_client = RedisClient()
