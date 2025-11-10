from typing import List
from ultralytics import YOLO
from app.detection.detector_interface import IDetector
from app.detection.person import Person
from app.core.logger import AppLogger
from app.core.config import MODEL_PATH


class YoloDetector(IDetector):
    def __init__(self, logger: AppLogger):
        self.logger = logger
        self.model = YOLO(str(MODEL_PATH))
        self.logger.info(f"YOLO model loaded from {MODEL_PATH}")

    def detect(self, frame) -> List[Person]:
        results = self.model(frame, verbose=False)

        persons: List[Person] = []

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                if cls == 0:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    conf = float(box.conf[0])
                    persons.append(Person(x1, y1, x2, y2, conf))

        return persons
