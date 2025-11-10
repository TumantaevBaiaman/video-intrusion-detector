import logging
from app.core.interfaces.logger_interface import ILogger
from app.core.config import LOG_FILE, LOG_LEVEL


class AppLogger(ILogger):
    def __init__(self, name: str = "app") -> None:
        self.logger = logging.getLogger(name)

        if not self.logger.handlers:
            self._configure()

    def _configure(self) -> None:
        self.logger.setLevel(LOG_LEVEL)

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
            "%Y-%m-%d %H:%M:%S"
        )

        console_handler = logging.StreamHandler()
        console_handler.setLevel(LOG_LEVEL)
        console_handler.setFormatter(formatter)

        file_handler = logging.FileHandler(LOG_FILE)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)

        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)

    def info(self, message: str) -> None:
        self.logger.info(message)

    def debug(self, message: str) -> None:
        self.logger.debug(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def error(self, message: str, exc: Exception | None = None) -> None:
        if exc:
            self.logger.error(f"{message} | Exception: {exc}", exc_info=True)
        else:
            self.logger.error(message)

    def exception(self, message: str) -> None:
        self.logger.exception(message)
