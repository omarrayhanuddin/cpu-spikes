import multiprocessing as mp
import os
import threading
import time

from fastapi import FastAPI, HTTPException, Query

PRIVATE_KEY = "omaropc"
DEFAULT_SECONDS = 5.0
MAX_SECONDS = 60.0

app = FastAPI(title="CPU Spike")


def _burn(duration: float) -> None:
    end = time.perf_counter() + duration
    x = 0
    while time.perf_counter() < end:
        x += 1


def _reap(processes: list[mp.Process]) -> None:
    for p in processes:
        p.join()


@app.get("/spike")
def spike(
    key: str = Query(..., description="Private key"),
    seconds: float = Query(DEFAULT_SECONDS, gt=0, le=MAX_SECONDS),
    workers: int | None = Query(None, ge=1, le=256),
):
    if key != PRIVATE_KEY:
        raise HTTPException(status_code=403, detail="Invalid key")

    n = workers or os.cpu_count() or 1
    processes = [
        mp.Process(target=_burn, args=(seconds,), daemon=True)
        for _ in range(n)
    ]
    for p in processes:
        p.start()

    threading.Thread(target=_reap, args=(processes,), daemon=True).start()

    return {"status": "spiking", "workers": n, "seconds": seconds}
