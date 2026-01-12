from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Deque, Iterable

from .job_parser import Job
from .server import JobServer


@dataclass
class JobState:
    job: Job
    task_index: int
    remaining_in_task: int

    @property
    def remaining_points(self) -> int:
        remaining_tasks = self.job.tasks[self.task_index + 1 :]
        return self.remaining_in_task + sum(remaining_tasks)

    def current_task_points(self) -> int:
        return self.job.tasks[self.task_index]


@dataclass
class SimulationResult:
    history: dict[int, int]


class WorkerSimulator:
    def __init__(
        self,
        server: JobServer,
        capacity: int | None = None,
        prioritize: bool = False,
        even_task_double_speed: bool = False,
    ) -> None:
        self.server = server
        self.capacity = capacity
        self.prioritize = prioritize
        self.even_task_double_speed = even_task_double_speed
        self._pending: Deque[Job] = deque()
        self._pending_high: Deque[Job] = deque()
        self._pending_low: Deque[Job] = deque()
        self._running: list[JobState] = []

    def simulate(self, start_time: int = 0) -> SimulationResult:
        history: dict[int, int] = {}
        time_cursor = start_time
        last_timestamp = self.server.max_timestamp()

        while time_cursor <= last_timestamp or self._pending or self._running or self._has_pending_priority():
            if time_cursor <= last_timestamp:
                self._enqueue_jobs(self.server.get_jobs_at(time_cursor))

            self._admit_jobs()
            executed_points = self._execute_jobs()
            history[time_cursor] = executed_points

            time_cursor += 1

        return SimulationResult(history=history)

    def _has_pending_priority(self) -> bool:
        return bool(self._pending_high or self._pending_low)

    def _enqueue_jobs(self, jobs: Iterable[Job]) -> None:
        for job in jobs:
            if self.prioritize:
                if job.priority.lower() == "high":
                    self._pending_high.append(job)
                else:
                    self._pending_low.append(job)
            else:
                self._pending.append(job)

    def _admit_jobs(self) -> None:
        if self.capacity is None:
            while self._pending:
                self._start_job(self._pending.popleft())
            while self._pending_high:
                self._start_job(self._pending_high.popleft())
            while self._pending_low:
                self._start_job(self._pending_low.popleft())
            return

        while True:
            next_job = self._peek_pending_job()
            if next_job is None:
                break
            if self._remaining_capacity() < next_job.total_points:
                if self.capacity is not None and next_job.total_points > self.capacity:
                    if not self._running:
                        self._start_job(self._pop_pending_job())
                        continue
                break
            self._start_job(self._pop_pending_job())

    def _peek_pending_job(self) -> Job | None:
        if self.prioritize:
            if self._pending_high:
                return self._pending_high[0]
            if self._pending_low:
                return self._pending_low[0]
            return None
        if self._pending:
            return self._pending[0]
        return None

    def _pop_pending_job(self) -> Job:
        if self.prioritize:
            if self._pending_high:
                return self._pending_high.popleft()
            return self._pending_low.popleft()
        return self._pending.popleft()

    def _remaining_capacity(self) -> int:
        if self.capacity is None:
            return 0
        used = sum(state.remaining_points for state in self._running)
        return max(self.capacity - used, 0)

    def _start_job(self, job: Job) -> None:
        if not job.tasks:
            return
        self._running.append(
            JobState(job=job, task_index=0, remaining_in_task=job.tasks[0])
        )

    def _execute_jobs(self) -> int:
        executed_points = 0
        finished_states: list[JobState] = []

        for state in self._running:
            speed = 1
            if self.even_task_double_speed and state.current_task_points() % 2 == 0:
                speed = 2
            consumed = min(speed, state.remaining_in_task)
            state.remaining_in_task -= consumed
            executed_points += consumed
            if state.remaining_in_task == 0:
                state.task_index += 1
                if state.task_index >= len(state.job.tasks):
                    finished_states.append(state)
                else:
                    state.remaining_in_task = state.job.tasks[state.task_index]

        if finished_states:
            self._running = [state for state in self._running if state not in finished_states]

        return executed_points
