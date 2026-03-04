## Address Book API (FastAPI)

"""This is a minimal address book REST API built with **FastAPI**, **SQLAlchemy**, and **SQLite**.

It allows API clients to:
- **Create** addresses
- **Retrieve** single and multiple addresses
- **Update** existing addresses
- **Delete** addresses
- **Search addresses within a distance** from given coordinates (geodesic distance using `geopy`)

The application is fully documented via FastAPI's interactive docs (Swagger UI)."""

### 1. Requirements
'''
- Python **3.13+** (recommended)
- `pip` for installing dependencies
'''
### 2. Setup

'''From the project root, run:'''

"""bash
pip install -r requirements.txt
"""

'''Optionally create and activate a virtual environment first:'''

"""bash
python -m venv .eastvantage_venv
.eastvantage_venv\Scripts\activate        # on Windows PowerShell
pip install -r requirements.txt
"""

### 3. Running the application
"""
From the project root:

bash
uvicorn app.main:app --reload


By default the API will be available at:

- Base URL: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
"""
### 4. Configuration
"""
Configuration is handled via environment variables using pydantic_settings `BaseSettings` (`app/config.py`):

- `APP_NAME` (optional)
- `DEBUG` (optional; `"true"` / `"false"`)
- `DATABASE_URL` (optional; default: `sqlite:///./address_book.sqlite3`)

You can create a `.env` file at the project root to override defaults:

env
APP_NAME=My Address Book API
DEBUG=true
DATABASE_URL=sqlite:///./address_book.sqlite3
"""

### 5. Database
"""
- Uses **SQLite** by default.
- Tables are created automatically on startup (`app/main.py` uses `Base.metadata.create_all`).
- The default DB file is `address_book.sqlite3` in the project root (ignored by `.gitignore`).
"""
### 6. API Overview
"""
All endpoints are available and testable through Swagger UI at `/docs`.
"""
#### 6.1 Address model (request/response)
"""
An address contains:
- **id** (int, read-only)
- **label** (str, required)
- **street** (str, optional)
- **city** (str, optional)
- **country** (str, optional)
- **latitude** (float, required, `-90 <= lat <= 90`)
- **longitude** (float, required, `-180 <= lon <= 180`)
- **created_at** (datetime, read-only)
- **updated_at** (datetime, read-only)
"""
#### 6.2 Endpoints
"""
- **Health check**
  - `GET /health`

- **Create address**
  - `POST /addresses`
  - Body: `AddressCreate`
  - Response: `Address`

- **List addresses**
  - `GET /addresses`
  - Query params:
    - `skip` (int, default 0)
    - `limit` (int, default 100, max 500)

- **Get single address**
  - `GET /addresses/{address_id}`

- **Update address**
  - `PUT /addresses/{address_id}`
  - Body: `AddressUpdate` (all fields optional)

- **Delete address**
  - `DELETE /addresses/{address_id}`
  - Returns `204 No Content` on success

- **Search nearby addresses**
  - `GET /addresses/nearby`
  - Query params:
    - `latitude` (float, required)
    - `longitude` (float, required)
    - `max_distance_km` (float, required, default 5.0, `> 0`)
    - `skip` (int, default 0)
    - `limit` (int, default 100, max 500)
  - Response: list of objects with:
    - `address` (Address)
    - `distance_km` (float; geodesic distance in kilometers)
"""
### 7. Logging
"""
Logging is configured in `app/logging_config.py` and enabled on startup:

- Logs include timestamp, level, logger name, and message.
- Each HTTP request and response is logged (method, path, status).
- Log level is `INFO` by default, `DEBUG` when `DEBUG=true` in config.
"""
### 8. Running Tests (optional)
"""
Tests are not included in this minimal implementation, but the project is structured to easily add them, for example under a `tests/` directory using `pytest`.
"""