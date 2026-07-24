"""
Controller layer.

Defines the FastAPI routes for job postings. Controllers are kept thin:
they parse/validate the request (via Pydantic schemas), delegate to the
service layer, and shape the HTTP response.
"""

from typing import List

from fastapi import APIRouter, HTTPException, Query, status

from com.htc.jobportal.repositories.job_repository import JobRepository
from com.htc.jobportal.schemas.job_schema import JobCreate, JobResponse, JobUpdate
from com.htc.jobportal.services.job_service import JobService

router = APIRouter(prefix="/api/jobs", tags=["Jobs"])

# Simple singleton wiring for this demo (no DI framework needed).
_repository = JobRepository()
_service = JobService(_repository)


@router.post("", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
def create_job(job_data: JobCreate) -> JobResponse:
    try:
        job = _service.create_job(job_data)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return job


@router.get("", response_model=List[JobResponse])
def list_jobs(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
) -> List[JobResponse]:
    return _service.list_jobs(skip=skip, limit=limit)


@router.get("/search", response_model=List[JobResponse])
def search_jobs(location: str = Query(..., min_length=1)) -> List[JobResponse]:
    return _service.search_jobs_by_location(location)


@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int) -> JobResponse:
    job = _service.get_job(job_id)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return job


@router.put("/{job_id}", response_model=JobResponse)
def update_job(job_id: int, job_data: JobUpdate) -> JobResponse:
    job = _service.update_job(job_id, job_data)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return job


@router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id: int) -> None:
    deleted = _service.delete_job(job_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
