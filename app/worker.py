import json
import logging
import os
import time
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "component": "worker",
            "env": os.getenv("APP_ENV", "dev"),
            "message": record.getMessage(),
        })


handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("worker")
logger.setLevel(os.getenv("LOG_LEVEL", "INFO"))
logger.handlers = [handler]


def run_worker():
    interval = int(os.getenv("WORKER_INTERVAL_SECONDS", "10"))
    logger.info(f"Worker started with interval={interval}s")
    tick = 0
    while True:
        tick += 1
        logger.info(f"Heartbeat processed tick={tick}")
        time.sleep(interval)


if __name__ == "__main__":
    run_worker()