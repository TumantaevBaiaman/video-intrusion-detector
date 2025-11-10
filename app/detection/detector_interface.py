from abc import ABC, abstractmethod
from typing import List
from app.detection.person import Person


class IDetector(ABC):

    @abstractmethod
    def detect(self, frame) -> List[Person]:
        pass
