from abc import ABC, abstractmethod


class ILogger(ABC):
    @abstractmethod
    def info(self, message: str): ...

    @abstractmethod
    def debug(self, message: str): ...

    @abstractmethod
    def warning(self, message: str): ...

    @abstractmethod
    def error(self, message: str, exc: Exception | None = None): ...
