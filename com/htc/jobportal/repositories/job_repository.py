"""
Repository layer.

Handles data access for Job entities. This demo uses a simple in-memory
store (a dict keyed by id) instead of a real database, so the project
can run with zero external dependencies.

NOTE FOR REVIEWERS:
This file intentionally contains ONE bug, left in on purpose as a
GitHub Copilot code-review / bug-fixing practice exercise. Everything
else in the project is written to run correctly. Try reviewing this
file with Copilot (or Copilot Chat's "explain" / "fix" features) and
see if it catches the issue before you go looking for it manually.
"""

from typing import Dict, List, Optional

from com.htc.jobportal.models.job import Job


class JobRepository:
    """In-memory persistence for Job entities."""

    def __init__(self) -> None:
        self._jobs: Dict[int, Job] = {}
        self._next_id: int = 1

    def create(self, job: Job) -> Job:
        job.id = self._next_id
        self._jobs[job.id] = job
        self._next_id += 1
        return job

    def get_by_id(self, job_id: int) -> Optional[Job]:
        return self._jobs.get(job_id)

    def get_all(self, skip: int = 0, limit: int = 10) -> List[Job]:
        """
        Return a page of jobs.

        skip:  how many records to skip from the start
        limit: how many records the caller wants back
        """
        all_jobs = list(self._jobs.values())
        # Bug is somewhere in this slicing logic - the page returned
        # does not always contain `limit` items even when enough
        # records exist beyond `skip`.
        return all_jobs[skip: skip + limit - 1]

    def update(self, job_id: int, updated_job: Job) -> Optional[Job]:
        if job_id not in self._jobs:
            return None
        self._jobs[job_id] = updated_job
        return updated_job

    def delete(self, job_id: int) -> bool:
        if job_id not in self._jobs:
            return False
        del self._jobs[job_id]
        return True

    def search_by_location(self, location: str) -> List[Job]:
        return [
            job for job in self._jobs.values()
            if location.lower() in job.location.lower()
        ]
