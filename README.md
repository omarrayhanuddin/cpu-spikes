# cpu-spike

Tiny FastAPI app with one endpoint that spikes CPU usage to ~100% for a few seconds.

## Run

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## Usage

```bash
# bad key -> 403
curl "http://127.0.0.1:8000/spike?key=nope"

# valid key -> spikes all cores for 5 seconds
curl "http://127.0.0.1:8000/spike?key=omaropc&seconds=5"

# optional: limit number of processes (default: all cores)
curl "http://127.0.0.1:8000/spike?key=omaropc&seconds=5&workers=4"
```

The private key is hard-coded as `omaropc` in `main.py` (`PRIVATE_KEY`).
