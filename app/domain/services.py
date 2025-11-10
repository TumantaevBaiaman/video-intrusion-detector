import time
from typing import Dict


class IntrusionService:
    def __init__(self, exit_delay_seconds: int = 3):
        self.exit_delay = exit_delay_seconds
        self.last_inside_time: Dict[int, float] = {}
        self.active_ids: Dict[int, bool] = {}

    def update(self, person_id: int, inside: bool) -> bool:
        now = time.time()

        if inside:
            self.last_inside_time[person_id] = now
            self.active_ids[person_id] = True
            return True

        last_time = self.last_inside_time.get(person_id)

        if last_time and (now - last_time < self.exit_delay):
            return True

        self.active_ids[person_id] = False
        return False

    def is_alarm(self) -> bool:
        return any(self.active_ids.values())
