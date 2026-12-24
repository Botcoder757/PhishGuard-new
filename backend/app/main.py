import os
import sys

# Ensure backend root is in sys.path regardless of working directory or uvicorn reloader subprocess
_backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _backend_dir not in sys.path:
    sys.path.insert(0, _backend_dir)

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import blocklist, copilot, deepscan, guard, health, link, metrics, qr, report, text, voice

# Setup logging
logging.basicConfig(
    level=logging.INFO if not settings.DEBUG else logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("phishguard")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing %s v%s...", settings.APP_NAME, settings.APP_VERSION)
    # Ensure artifacts directory exists
    settings.ML_ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    yield
    logger.info("Shutting down %s...", settings.APP_NAME)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API for PhishGuard - Real-time AI Phishing Detection & Prevention",
    lifespan=lifespan,
)

# Enable CORS for Flutter mobile/web
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ORIGINS != ["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root level health check for cloud probes & phone connectivity test
app.include_router(health.router)
app.include_router(health.router, prefix=settings.API_V1_STR)

_API_ROUTERS = (
    link.router,
    text.router,
    voice.router,
    qr.router,
    deepscan.router,
    blocklist.router,
    metrics.router,
    report.router,
    guard.router,
    copilot.router,
)

# Expose versioned (/v1) routes and unprefixed routes for backwards compatibility
for _router in _API_ROUTERS:
    app.include_router(_router, prefix=settings.API_V1_STR)
    app.include_router(_router)


@app.get("/")
async def root():
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": "/health",
    }
