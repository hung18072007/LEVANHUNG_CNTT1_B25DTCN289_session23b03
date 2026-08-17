import logging
import time
import uuid
from fastapi import Request

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger("api_logger")

async def custom_logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time
    process_time_ms = f"{process_time * 1000:.2f}ms"

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = process_time_ms

    logger.info(
        f"[{request_id}] {request.method} {request.url.path} - "
        f"Status: {response.status_code} - Time: {process_time_ms}"
    )

    return response
