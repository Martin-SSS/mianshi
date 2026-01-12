from __future__ import annotations

from pathlib import Path

from .dataset import load_jobs_from_zip
from .plots import plot_history
from .server import JobServer
from .worker import WorkerSimulator


def run_all(output_dir: Path) -> None:
    jobs = load_jobs_from_zip("job_list.zip")
    server = JobServer.from_jobs(jobs)

    baseline = WorkerSimulator(server)
    baseline_result = baseline.simulate()
    plot_history(
        baseline_result.history,
        "Executing Points Over Time (No Capacity)",
        output_dir / "executing_points_baseline.svg",
    )

    capacity = WorkerSimulator(server, capacity=15)
    capacity_result = capacity.simulate()
    plot_history(
        capacity_result.history,
        "Executing Points Over Time (Capacity=15)",
        output_dir / "executing_points_capacity_15.svg",
    )

    priority = WorkerSimulator(server, capacity=15, prioritize=True)
    priority_result = priority.simulate()
    plot_history(
        priority_result.history,
        "Executing Points Over Time (Capacity=15, Priority)",
        output_dir / "executing_points_capacity_15_priority.svg",
    )

    even_speed = WorkerSimulator(server, even_task_double_speed=True)
    even_speed_result = even_speed.simulate()
    plot_history(
        even_speed_result.history,
        "Executing Points Over Time (Even Tasks Double Speed)",
        output_dir / "executing_points_even_double_speed.svg",
    )


if __name__ == "__main__":
    output_dir = Path("output")
    run_all(output_dir)
