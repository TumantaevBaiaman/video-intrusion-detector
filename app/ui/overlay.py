import cv2
from shapely.geometry import Point, Polygon
from app.domain.entities import Zone
from app.detection.person import Person


def draw_zone(frame, points):
    pts = [(int(x), int(y)) for x, y in points]
    for i in range(len(pts)):
        cv2.line(frame, pts[i], pts[(i + 1) % len(pts)], (0, 0, 255), 2)
        cv2.circle(frame, pts[i], 4, (0, 0, 255), -1)


def draw_person(frame, person: Person):
    cv2.rectangle(frame, (person.x1, person.y1), (person.x2, person.y2), (0, 255, 255), 2)

    label = f"ID {person.track_id}"
    cv2.putText(frame, label, (person.x1, person.y1 - 6),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    cv2.circle(frame, (person.x_center, person.y_center), 4, (0, 255, 0), -1)


def draw_alarm(frame):
    cv2.putText(frame, "ALARM!", (40, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.8, (0, 0, 255), 4)
