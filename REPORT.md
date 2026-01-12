# Simulation Report

## Task 1: Parsing + Server + Worker

- Implemented a parser that reads each `.job` file into a structured `Job` record with
  `JobID`, `Created`, `Priority`, and `Tasks`.
- Implemented a server index that maps `Created` timestamps to lists of jobs.
- Implemented a worker simulator that pulls new jobs each simulated second, executes
  tasks sequentially per `JobID`, and runs multiple jobs concurrently. Each active job
  consumes one execution point per second.

## Task 2: Capacity + Priority

- Added a capacity limit so the total remaining points of running jobs cannot exceed
  the capacity. New jobs wait until there is available capacity.
- Added priority scheduling so `High` jobs are admitted before `Low` when capacity is
  constrained.

## Task 3 (Optional): 3.3 Even Task Double Speed

- Implemented the optional rule where a task with an even point count consumes two
  points per second until completion.
- The resulting chart is saved as `output/executing_points_even_double_speed.svg`.

## Generated Charts

- `output/executing_points_baseline.svg`: no capacity limit.
- `output/executing_points_capacity_15.svg`: capacity set to 15.
- `output/executing_points_capacity_15_priority.svg`: capacity 15 with priority.
- `output/executing_points_even_double_speed.svg`: optional rule 3.3.
