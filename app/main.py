import json
import logging
import os
import time
from datetime import datetime, timezone

from fastapi import FastAPI, Request


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "service": os.getenv("SERVICE_NAME", "cloud-service-starter"),
            "env": os.getenv("APP_ENV", "dev"),
            "message": record.getMessage(),
        }
        return json.dumps(log_record)


handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("app")
logger.setLevel(os.getenv("LOG_LEVEL", "INFO"))
logger.handlers = [handler]

app = FastAPI(title="Cloud Service Starter")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration_ms = round((time.time() - start) * 1000, 2)
    logger.info(
        f"{request.method} {request.url.path} status={response.status_code} duration_ms={duration_ms}"
    )
    return response


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": os.getenv("SERVICE_NAME", "cloud-service-starter"),
        "env": os.getenv("APP_ENV", "dev"),
    }