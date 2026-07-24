# Job Web Portal

A simple job-portal REST API built with **FastAPI**, following a
**layered architecture**. Data is stored in memory, so there's no
database setup needed to run it.

## Package structure

```
com/htc/jobportal/
├── main.py                 # FastAPI app creation and router wiring
├── controllers/
│   └── job_controller.py   # HTTP routes (thin, delegate to services)
├── services/
│   └── job_service.py      # Business logic / validation rules
├── repositories/
│   └── job_repository.py   # Data access (in-memory store)
├── models/
│   └── job.py               # Domain entity (framework-agnostic)
└── schemas/
    └── job_schema.py        # Pydantic request/response DTOs
```

Package naming follows `com.htc.jobportal.<layer>`, matching the
`com.htc.projectname.packagename` convention.

## Running it

```bash
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn com.htc.jobportal.main:app --reload
```

Then open http://127.0.0.1:8000/docs for interactive Swagger docs.

## Endpoints

| Method | Path                    | Description            |
|--------|-------------------------|-------------------------|
| POST   | /api/jobs                | Create a job posting    |
| GET    | /api/jobs                | List jobs (paginated)   |
| GET    | /api/jobs/search?location=| Search jobs by location |
| GET    | /api/jobs/{job_id}        | Get a single job        |
| PUT    | /api/jobs/{job_id}        | Update a job             |
| DELETE | /api/jobs/{job_id}        | Delete a job             |

## GitHub Copilot practice exercise

One file in this project — **`com/htc/jobportal/repositories/job_repository.py`**
— contains **one intentional bug** in the pagination logic of
`get_all()`. Everything else runs correctly.

Suggested exercise:
1. Open `job_repository.py` in your editor with Copilot enabled.
2. Ask Copilot Chat to review the file or explain `get_all()`.
3. See whether it identifies that the returned page is always one
   item short of `limit` (an off-by-one slicing error).
4. Try asking Copilot to fix it, then verify by creating a few jobs
   via `/docs` and calling `GET /api/jobs?limit=5`.
