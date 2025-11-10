import json
from pathlib import Path
from app.domain.entities import Zone
from app.core.config import ZONE_FILE


class ZoneStorage:
    @staticmethod
    def save(zones: list[Zone]):
        data = [ {"points": z.points, "id": z.id} for z in zones ]
        with open(ZONE_FILE, "w") as f:
            json.dump(data, f, indent=4)

    @staticmethod
    def load() -> list[Zone]:
        zone_path = Path(ZONE_FILE)

        if not zone_path.exists():
            return []

        with open(zone_path) as f:
            data = json.load(f)
            return [Zone(points=z["points"], id=z.get("id")) for z in data]
