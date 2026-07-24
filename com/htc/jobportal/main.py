"""
Application entrypoint.

Creates the FastAPI app and wires up the controller (router) layer.
Run with:
    uvicorn com.htc.jobportal.main:app --reload
"""

from fastapi import FastAPI

from com.htc.jobportal.controllers.job_controller import router as job_router

app = FastAPI(
    title="Job Web Portal",
    description="A simple layered-architecture job portal built with FastAPI.",
    version="1.0.0",
)

app.include_router(job_router)


@app.get("/", tags=["Health"])
def health_check() -> dict:
    return {"status": "ok", "service": "job-web-portal"}
