import logging
import os
import time

env = os.environ.get("ENVIRONMENT", "local")

class CustomFormatter(logging.Formatter):
    COLORS = {
        'DEBUG': '\033[38;5;246m',  # Light grey
        'INFO': '\033[32m',  # Green
        'WARNING': '\033[33m',  # Yellow
        'ERROR': '\033[31m',  # Red
        'CRITICAL': '\033[31m'  # Red
    }

    def format_time(self, record, datefmt=None):
        ct = self.converter(record.created)
        s = time.strftime('%H:%M', ct)  # No seconds
        ms = int(record.msecs)
        return f"{s}.{ms:03d}"

    def color_text(self, text, color_code) -> str:
        return f"{color_code}{text}\033[0m"

    def format(self, record):
        formatted_log = super().format(record)

        semicolon = ":".ljust(9 - len(record.levelname))
        levelname = record.levelname
        colored_levelname = self.color_text(levelname, self.COLORS.get(record.levelname, ''))
        colored_levelname = f"{colored_levelname}{semicolon}"
        colored_time = self.color_text(self.formatTime(record), '\033[38;5;246m')  # Light grey
        colored_name = self.color_text(record.name, '\033[35m')  # Magenta
        colored_fileinfo = self.color_text(f"[{record.filename}:{record.funcName}:{record.lineno}]",
                                           '\033[38;5;246m')  # Light grey

        formatted_log = formatted_log.replace(record.levelname.ljust(8), colored_levelname)
        formatted_log = formatted_log.replace(record.asctime, colored_time)
        formatted_log = formatted_log.replace(record.name, colored_name)
        formatted_log = formatted_log.replace(f"[{record.filename}:{record.funcName}:{record.lineno}]",
                                              colored_fileinfo)

        return f"{colored_levelname} {formatted_log}"


def get_logger(name: str, level=logging.DEBUG):
    short_name = name.split('.')[-1]

    logger = logging.getLogger(f"hai_{short_name}")
    logger.setLevel(level)

    formatter = CustomFormatter('%(asctime)s - %(name)s - [%(funcName)s:%(lineno)d] -> %(message)s')

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)
    logger.propagate = False

    return logger

def disable_logger(name: str):
    """Disables the logger with the given name."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.CRITICAL)  # Suppress all log messages for this logger
    logger.handlers.clear()            # Remove all attached handlers
    logger.propagate = False

def silence_loggers():
    uvicorn_loggers = ['uvicorn', 'uvicorn.error', 'uvicorn.access']
    for logger_name in uvicorn_loggers:
        logger = logging.getLogger(logger_name)
        logger.setLevel(logging.CRITICAL)


# Mute predefined loggers
disable_logger("speechbrain.utils.quirks")
disable_logger("httpx")
