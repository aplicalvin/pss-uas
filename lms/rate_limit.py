from functools import wraps
from django.core.cache import cache
from ninja.errors import HttpError

def rate_limit(key_prefix, limit=5, timeout=60):
    def decorator(func):
        @wraps(func)  # ⬅️ INI KUNCI
        def wrapper(request, *args, **kwargs):
            key = f"{key_prefix}:{request.META.get('REMOTE_ADDR')}"
            count = cache.get(key, 0)

            if count >= limit:
                raise HttpError(429, "Too Many Requests")

            cache.set(key, count + 1, timeout)
            return func(request, *args, **kwargs)

        return wrapper
    return decorator

