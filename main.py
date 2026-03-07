from fastapi import FastAPI

from app.api.endpoints import activities, buildings, organizations

app = FastAPI(
    title="Справочник организаций API",
    description="REST API для управления справочником организаций, зданий и деятельности",
    version="1.0.0",
)

app.include_router(buildings.router, prefix="/api")
app.include_router(activities.router, prefix="/api")
app.include_router(organizations.router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "Справочник организаций API"}


@app.get("/health")
async def health():
    return {"status": "ok"}
