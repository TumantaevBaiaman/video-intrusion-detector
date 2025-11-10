import time
import cv2

from app.core.logger import AppLogger
from app.core.config import VIDEO_PATH
from app.infrastructure.video_reader import VideoReader
from app.infrastructure.zone_storage import ZoneStorage
from app.detection.yolo_detector import YoloDetector
from app.detection.deep_sort_tracker import DeepSortTracker
from app.domain.services import IntrusionService
from app.ui.overlay import draw_zone, draw_alarm, draw_person


def main():
    logger = AppLogger()

    zones = ZoneStorage.load()
    if not zones:
        logger.error("No restricted zones found. Run zone selector first.")
        return

    logger.info(f"Loaded {len(zones)} restricted zones")

    video = VideoReader(VIDEO_PATH)
    detector = YoloDetector(logger)
    tracker = DeepSortTracker()
    intrusion = IntrusionService(exit_delay_seconds=3)

    while True:
        ret, frame = video.read()
        if not ret:
            break

        persons = detector.detect(frame)

        tracked_persons = tracker.update(frame, persons)

        for zone in zones:
            draw_zone(frame, zone.points)

        for p in tracked_persons:
            inside = any(zone.contains((p.x_center, p.y_center)) for zone in zones)
            if intrusion.update(p.track_id, inside):
                draw_alarm(frame)
            draw_person(frame, p)

        if intrusion.is_alarm():
            draw_alarm(frame)

        cv2.imshow("Video Intrusion Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    video.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
