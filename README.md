# Simple Microservice

A minimal Python microservice for learning the basics.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

The service runs on http://localhost:5000

## Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /api/hello/<name>` - Personalized greeting
