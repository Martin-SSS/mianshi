from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable

from .job_parser import Job, format_timestamp


@dataclass
class JobServer:
    jobs_by_created: dict[int, list[Job]]

    @classmethod
    def from_jobs(cls, jobs: Iterable[Job]) -> "JobServer":
        grouped: dict[int, list[Job]] = defaultdict(list)
        for job in jobs:
            grouped[job.created].append(job)
        for created in grouped:
            grouped[created].sort(key=lambda j: j.job_id)
        return cls(jobs_by_created=dict(grouped))

    def get_jobs_at(self, timestamp: int) -> list[Job]:
        return list(self.jobs_by_created.get(timestamp, []))

    def max_timestamp(self) -> int:
        if not self.jobs_by_created:
            return 0
        return max(self.jobs_by_created)

    def get_jobs_at_label(self, timestamp_label: str) -> list[Job]:
        from .job_parser import parse_timestamp

        timestamp = parse_timestamp(timestamp_label)
        return self.get_jobs_at(timestamp)

    def available_timestamps(self) -> list[str]:
        return [format_timestamp(ts) for ts in sorted(self.jobs_by_created)]
