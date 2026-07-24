"""
Domain model layer.

This module defines the core Job entity used across the application.
It is intentionally framework-agnostic (no FastAPI / Pydantic imports)
so that the business rules stay independent of the web layer.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class JobStatus(str, Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    DRAFT = "DRAFT"


@dataclass
class Job:
    id: int
    title: str
    company: str
    location: str
    description: str
    salary_min: float
    salary_max: float
    status: JobStatus = JobStatus.OPEN
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
