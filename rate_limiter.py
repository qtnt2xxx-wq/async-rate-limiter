import asyncio
import time

class AsyncRateLimiter:
    def __init__(self, rate: float, burst: int):
        self.rate = float(rate)
        self.burst = int(burst)
        self.tokens = float(burst)
        self.last_update = time.monotonic()
        self.lock = asyncio.Lock()

    async def acquire(self, tokens: int = 1):
        if tokens > self.burst:
            raise ValueError("Requested tokens exceed burst capacity")
        while True:
            async with self.lock:
                now = time.monotonic()
                elapsed = now - self.last_update
                self.last_update = now
                self.tokens = min(float(self.burst), self.tokens + elapsed * self.rate)
                
                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return True
                
                deficit = tokens - self.tokens
                sleep_time = deficit / self.rate
            await asyncio.sleep(sleep_time)

    async def __aenter__(self):
        await self.acquire(1)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass
