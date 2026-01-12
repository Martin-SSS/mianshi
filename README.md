# Job Scheduler Simulation

This project parses the `job_list.zip` dataset and simulates job execution with
capacity and priority scheduling rules. It outputs charts of executing points
per second.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
```

## Run simulations

```bash
python -m src.run_simulations
```

Charts are written to the `output/` directory as SVG files.

## Packaging

```bash
make package
```

This produces `firstname.lastname.tar` in the project root.
