"""
Schema layer (DTOs).

Pydantic models used for request validation and response serialization.
Keeping these separate from the domain model (models/job.py) means the
API contract can evolve independently of the internal representation.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from com.htc.jobportal.models.job import JobStatus


class JobCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    company: str = Field(..., min_length=1, max_length=120)
    location: str = Field(..., min_length=1, max_length=120)
    description: str = Field(..., min_length=1)
    salary_min: float = Field(..., ge=0)
    salary_max: float = Field(..., ge=0)


class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    status: Optional[JobStatus] = None


class JobResponse(BaseModel):
    id: int
    title: str
    company: str
    location: str
    description: str
    salary_min: float
    salary_max: float
    status: JobStatus
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
