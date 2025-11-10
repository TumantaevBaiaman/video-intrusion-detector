from dataclasses import dataclass
from typing import Tuple, List
from shapely.geometry import Point, Polygon


@dataclass
class Zone:
    points: List[Tuple[int, int]]
    id: str | None = None

    def __post_init__(self):
        self._polygon = Polygon(self.points)

    def contains(self, point: Tuple[int, int]) -> bool:
        return self._polygon.contains(Point(point))
