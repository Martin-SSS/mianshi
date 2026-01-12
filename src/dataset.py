from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Iterable

from .job_parser import Job, parse_job_content


def iter_job_files_in_zip(zip_path: str | Path) -> Iterable[Job]:
    zip_path = Path(zip_path)
    with zipfile.ZipFile(zip_path) as zip_file:
        for name in sorted(zip_file.namelist()):
            if not name.endswith('.job'):
                continue
            with zip_file.open(name) as handle:
                content = handle.read().decode("utf-8")
            yield parse_job_content(content)


def load_jobs_from_zip(zip_path: str | Path) -> list[Job]:
    return list(iter_job_files_in_zip(zip_path))
