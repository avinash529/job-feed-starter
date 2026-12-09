# Job Feed Starter

A small Python job feed API that cleans, filters, and searches fictional job postings. The project focuses on fresher-friendly job discovery.

## Features

- City normalization and alias handling.
- Minimum experience extraction from experience ranges.
- Fresher job filtering.
- Case-insensitive duplicate detection.
- URL tracking parameter cleanup.
- Search jobs by city and role.
- Results sorted by newest posting date.
- JSON HTTP API.

## Requirements

- Python 3.10 or above
- pytest

## Project Setup

Clone the repository:

```bash
git clone https://github.com/avinash529/job-feed-starter.git
cd job-feed-starter
```

Install pytest:

```bash
python -m pip install pytest
```

## Run Tests

```bash
python -m pytest -v
```

## Run the API

From the project root:

```bash
python -m jobfeed.api
```

The API will run at:

http://127.0.0.1:8000

## API Endpoint

### GET /jobs

Returns job listings as JSON.

Supported query parameters:

| Parameter    | Description         | Example |
|--------------|---------------------|---------|
| city         | Filter by city      | `city=Pune` |
| q            | Search job titles   | `q=analyst` |
| fresher_only | Filter fresher jobs | `fresher_only=true` |

By default, only fresher jobs are returned.

### Example Requests

Get all fresher jobs:

`http://127.0.0.1:8000/jobs`

Search jobs in Pune:

`http://127.0.0.1:8000/jobs?city=Pune`

Search analyst jobs:

`http://127.0.0.1:8000/jobs?q=analyst`

Combine filters:

`http://127.0.0.1:8000/jobs?city=Pune&q=analyst`

Get all experience levels:

`http://127.0.0.1:8000/jobs?fresher_only=false`

## Response Example

```json
[
    {
        "id": "J156",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-13",
        "url": "https://jobs.example.com/156"
    }
]
```

## Notes

See [NOTES.md](NOTES.md) for implementation details and fixes.