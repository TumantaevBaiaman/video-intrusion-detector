from typing import List
from app.detection.person import Person
from abc import ABC, abstractmethod


class BaseTracker(ABC):
    @abstractmethod
    def update(self, frame, persons: List[Person]) -> List[Person]:
        pass
