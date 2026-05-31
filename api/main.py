from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import session, stats

app = FastAPI(
    title="Rep Counter API",
    description="Real time bicep curl counter with form detection",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(
    session.router,
    prefix="/session",
    tags=["Session"]
)

app.include_router(
    stats.router,
    prefix="/stats",
    tags=["Stats"]
)


@app.get("/")
async def root():
    return {
        "message": "Rep Counter API is running",
        "docs": "http://localhost:8000/docs"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}