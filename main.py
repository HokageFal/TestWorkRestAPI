from fastapi import FastAPI

app = FastAPI(
)


@app.get("/")
async def root():
    return {"message": "asdasd"}


@app.get("/health")
async def health():
    return {"status": "ok"}
