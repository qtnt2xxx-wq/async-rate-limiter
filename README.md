# AsyncRateLimiter

A lightweight, zero-dependency Python async rate limiter utilizing the Token Bucket algorithm.

## Features
- Precise token bucket rate limiting for asyncio applications.
- Supports burst capacity and refill rates.
- Fully tested with comprehensive unit tests.

## Installation & Usage
```python
import asyncio
from rate_limiter import AsyncRateLimiter

async def main():
    limiter = AsyncRateLimiter(rate=5.0, burst=10) # 5 tokens per second, max burst 10
    async with limiter:
        print("Executing rate-limited task...")

asyncio.run(main())
```
