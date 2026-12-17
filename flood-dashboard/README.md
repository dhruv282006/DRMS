# DRMS application

This directory contains the FastAPI backend and React 19 / Vite frontend for the Disaster Relief Management System.

See the [project README](../README.md) for complete Windows, macOS, and Linux setup instructions, required Python/Node versions, optional API keys, troubleshooting, and deployment notes.

- Backend: `backend/`, API at <http://127.0.0.1:8000>, API docs at <http://127.0.0.1:8000/docs>.
- Frontend: `frontend/`, dashboard at <http://localhost:5173>.
- Runtime datasets, map boundaries, and the saved prediction model are included.
- Both servers run together; the frontend development server proxies `/api` to the backend.
- Docker Compose and Render configuration files are scaffolds; their referenced Dockerfile is not included.
