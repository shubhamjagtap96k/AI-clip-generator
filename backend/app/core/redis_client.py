import json
from typing import Any, Optional
import redis.asyncio as aioredis
from backend.app.core.config import settings

class RedisManager:
    _instance: Optional[aioredis.Redis] = None

    @classmethod
    def get_client(cls) -> aioredis.Redis:
        if cls._instance is None:
            cls._instance = aioredis.from_url(
                settings.REDIS_URL,
                decode_responses=True,
                max_connections=50
            )
        return cls._instance

    @classmethod
    async def publish_progress(cls, job_id: str, step: str, progress_pct: int, message: str, metadata: dict = None):
        """Publishes real-time pipeline status over Redis pub/sub channel for frontend SSE/WebSocket streaming."""
        payload = {
            "job_id": job_id,
            "step": step,
            "progress": progress_pct,
            "message": message,
            "metadata": metadata or {}
        }
        client = cls.get_client()
        channel = f"job_progress:{job_id}"
        await client.publish(channel, json.dumps(payload))
        # Also cache the latest state for 24 hours
        await client.setex(f"job_state:{job_id}", 86400, json.dumps(payload))

    @classmethod
    async def get_job_state(cls, job_id: str) -> Optional[dict]:
        client = cls.get_client()
        data = await client.get(f"job_state:{job_id}")
        return json.loads(data) if data else None

redis_manager = RedisManager()
