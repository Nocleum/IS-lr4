from __future__ import annotations
from pathlib import Path
import json, time
from .common import append_jsonl, json_dump, utc_now

class EpisodeTrace:
    def __init__(self, path: str | Path, episode_id: str, mode: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.events_path = self.path.with_suffix(".jsonl")
        self.events_path.parent.mkdir(parents=True, exist_ok=True)
        self.events_path.touch(exist_ok=True)
        self.episode_id = episode_id
        self.mode = mode
        self.started = time.perf_counter()
        self.events = []
        self.add({"type": "episode_trace_resume" if self.events_path.stat().st_size else "episode_trace_start"})
        self.summary = {}

    def add(self, event: dict):
        event = {"timestamp": utc_now(), **event}
        self.events.append(event)
        append_jsonl(self.events_path, event)

    def finish(self, summary: dict):
        self.summary = {
            "episode_id": self.episode_id,
            "mode": self.mode,
            "duration_s": time.perf_counter() - self.started,
            "events": self.events,
            "summary": summary,
        }
        json_dump(self.summary, self.path)
        return self.summary
