"""
Service layer.

Contains the business logic for job postings. Controllers call into
this layer instead of talking to the repository directly, which keeps
validation/business rules out of the web layer and out of the data
access layer.
"""

from datetime import datetime
from typing import List, Optional

from com.htc.jobportal.models.job import Job, JobStatus
from com.htc.jobportal.repositories.job_repository import JobRepository
from com.htc.jobportal.schemas.job_schema import JobCreate, JobUpdate


class JobService:
    def __init__(self, repository: JobRepository) -> None:
        self._repository = repository

    def create_job(self, job_data: JobCreate) -> Job:
        if job_data.salary_min > job_data.salary_max:
            raise ValueError("salary_min cannot be greater than salary_max")

        job = Job(
            id=0,  # assigned by the repository
            title=job_data.title,
            company=job_data.company,
            location=job_data.location,
            description=job_data.description,
            salary_min=job_data.salary_min,
            salary_max=job_data.salary_max,
            status=JobStatus.OPEN,
        )
        return self._repository.create(job)

    def get_job(self, job_id: int) -> Optional[Job]:
        return self._repository.get_by_id(job_id)

    def list_jobs(self, skip: int = 0, limit: int = 10) -> List[Job]:
        return self._repository.get_all(skip=skip, limit=limit)

    def update_job(self, job_id: int, job_data: JobUpdate) -> Optional[Job]:
        existing = self._repository.get_by_id(job_id)
        if existing is None:
            return None

        update_fields = job_data.model_dump(exclude_unset=True)
        for field_name, value in update_fields.items():
            setattr(existing, field_name, value)
        existing.updated_at = datetime.utcnow()

        return self._repository.update(job_id, existing)

    def delete_job(self, job_id: int) -> bool:
        return self._repository.delete(job_id)

    def search_jobs_by_location(self, location: str) -> List[Job]:
        return self._repository.search_by_location(location)
