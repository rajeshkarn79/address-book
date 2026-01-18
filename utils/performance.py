import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger("address_book_api")


def timer(func: Callable) -> Callable:
    @functools.wraps(func)
    async def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        result = await func(*args, **kwargs)
        end_time = time.perf_counter()
        execution_time = (end_time - start_time) * 1000
        
        logger.info(f"⚡ {func.__name__} executed in {execution_time:.2f}ms")
        return result
    
    return wrapper


class PerformanceMonitor:
    def __init__(self, operation_name: str):
        self.operation_name = operation_name
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.perf_counter()
        execution_time = (end_time - self.start_time) * 1000
        logger.info(f"⚡ {self.operation_name} completed in {execution_time:.2f}ms")


async def log_request_performance(request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = (time.perf_counter() - start_time) * 1000
    
    response.headers["X-Process-Time"] = f"{process_time:.2f}ms"
    logger.info(f"📊 {request.method} {request.url.path} - {process_time:.2f}ms")
    
    return response
