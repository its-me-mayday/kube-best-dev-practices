from fastapi import FastAPI, Response, status

app = FastAPI()
_serving = True

@app.on_event("shutdown")
def _on_shutdown():
    global _serving
    _serving = False

@app.get("/livez")
def livez():
    return {"status": "alive"}

@app.get("/readyz")
def readyz(response: Response):
    if not _serving:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "not_ready"}
    return {"status": "ready"}