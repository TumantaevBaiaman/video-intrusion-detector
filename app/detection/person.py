class Person:
    def __init__(self, x1: int, y1: int, x2: int, y2: int, confidence: float, track_id: int | None = None):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.confidence = confidence
        self.track_id = track_id

    @property
    def x_center(self) -> int:
        return int((self.x1 + self.x2) / 2)

    @property
    def y_center(self) -> int:
        return int((self.y1 + self.y2) / 2)
