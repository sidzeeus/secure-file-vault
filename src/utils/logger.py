import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    """Formats logs as JSON for better CloudWatch querying."""
    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "aws_request_id": getattr(record, "aws_request_id", "N/A")
        }
        return json.dumps(log_record)

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(JSONFormatter())
        logger.addHandler(handler)
    return logger
