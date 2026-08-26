from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analyze import router


app = FastAPI(
    title="ResumeIQ",
    description="AI Resume Analysis and ATS Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def root():
    return {
        "message": "ResumeIQ API is running"
    }