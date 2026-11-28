import unittest
import asyncio
import time
from rate_limiter import AsyncRateLimiter

class TestAsyncRateLimiter(unittest.TestCase):
    def test_init(self):
        limiter = AsyncRateLimiter(rate=10.0, burst=5)
        self.assertEqual(limiter.rate, 10.0)
        self.assertEqual(limiter.burst, 5)

    def test_acquire_sync_wrapper(self):
        async def run():
            limiter = AsyncRateLimiter(rate=100.0, burst=2)
            await limiter.acquire(1)
            async with limiter:
                pass
            return True
        self.assertTrue(asyncio.run(run()))

if __name__ == '__main__':
    unittest.main()
