# Simple Flask App

A minimal Flask web application with HTML templates, static styling, a greeting form, and a JSON health endpoint.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Or using the Flask CLI:

```bash
flask --app app run --debug
```

Then visit `http://127.0.0.1:5000/`.

## Endpoints

- `GET /` — Home page with an optional `?name=<value>` query parameter for a personalized greeting.
- `GET /api/health` — Returns `{"status": "ok"}`.

## Tests

```bash
python -m unittest discover -s tests
```
