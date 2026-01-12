from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Job:
    job_id: int
    created: int
    priority: str
    tasks: list[int]

    @property
    def total_points(self) -> int:
        return sum(self.tasks)

    def created_timestamp(self) -> str:
        return format_timestamp(self.created)


def parse_timestamp(value: str) -> int:
    value = value.strip()
    if not value:
        raise ValueError("timestamp cannot be empty")
    parsed = datetime.strptime(value, "%H:%M:%S")
    delta = timedelta(
        hours=parsed.hour,
        minutes=parsed.minute,
        seconds=parsed.second,
    )
    return int(delta.total_seconds())


def format_timestamp(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("timestamp cannot be negative")
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def parse_job_content(content: str) -> Job:
    sections: dict[str, list[str]] = {}
    current_key: str | None = None
    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            current_key = line.strip("[]")
            sections[current_key] = []
            continue
        if current_key is None:
            raise ValueError(f"Malformed job file at line: {raw_line}")
        sections[current_key].append(line)

    try:
        job_id = int(sections["JobID"][0])
        created = parse_timestamp(sections["Created"][0])
        priority = sections["Priority"][0]
        tasks = [int(value) for value in sections["Tasks"]]
    except KeyError as exc:
        raise ValueError(f"Missing field in job file: {exc}") from exc

    return Job(job_id=job_id, created=created, priority=priority, tasks=tasks)


def parse_job_file(path: str | Path) -> Job:
    content = Path(path).read_text(encoding="utf-8")
    return parse_job_content(content)


def load_jobs(paths: Iterable[str | Path]) -> list[Job]:
    return [parse_job_file(path) for path in paths]
