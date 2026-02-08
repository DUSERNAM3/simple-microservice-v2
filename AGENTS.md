# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

A minimal Flask microservice for learning. Single-file architecture (`app.py`) with three JSON endpoints.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server (dev mode with hot reload)
python app.py
# Server runs at http://localhost:5000

# Test endpoints manually
curl http://localhost:5000/health
curl http://localhost:5000/api/hello/World
```

## Architecture

- `app.py` — Single entry point containing all routes and Flask app initialization
- All endpoints return JSON responses via `jsonify()`
- No database, no external services — pure stateless HTTP

## API Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check for monitoring |
| GET | `/api/hello/<name>` | Dynamic greeting with path parameter |
