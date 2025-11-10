from deep_sort_realtime.deepsort_tracker import DeepSort
from app.detection.person import Person
from app.detection.tracker_interface import BaseTracker


class DeepSortTracker(BaseTracker):
    def __init__(self, max_age=30, n_init=2):
        self.tracker = DeepSort(max_age=max_age, n_init=n_init)

    def update(self, frame, persons: list[Person]) -> list[Person]:
        detections = [
            ([p.x1, p.y1, p.x2 - p.x1, p.y2 - p.y1], p.confidence, "person")
            for p in persons
        ]

        tracks = self.tracker.update_tracks(detections, frame=frame)
        tracked = []

        for track in tracks:
            if not track.is_confirmed():
                continue

            x1, y1, x2, y2 = track.to_ltrb()
            tracked.append(
                Person(
                    int(x1), int(y1), int(x2), int(y2),
                    confidence=1.0,
                    track_id=track.track_id
                )
            )

        return tracked
