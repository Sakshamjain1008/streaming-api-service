
import json
import logging
from datetime import datetime, timezone


class JSONFormatter(logging.Formatter):

    def format(self, record):

        log_data = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage()
        }

        if record.exc_info:
            log_data["exception"] = self.formatException(
                record.exc_info
            )

        return json.dumps(log_data)


def setup_logging(log_level="INFO"):

    handler = logging.StreamHandler()

    handler.setFormatter(JSONFormatter())

    root_logger = logging.getLogger()

    root_logger.setLevel(log_level)

    root_logger.handlers.clear()

    root_logger.addHandler(handler)
