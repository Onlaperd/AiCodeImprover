from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.core.logger_config import setup_logging, get_logger
from app.api.routers.agent_router import agent_router
from app.api.routers.session_router import session_router

app = FastAPI()

setup_logging()
logger = get_logger("main")

async def lifespan(app: FastAPI):
    logger.info("Starting up the app")
    logger.info("The app has started")
    yield
    logger.info("The app has closed")

app = FastAPI(lifespan=lifespan)
app.include_router(agent_router)
app.include_router(session_router)

@app.get("/")
async def root():
    return RedirectResponse(url="/docs")

from fastapi.middleware.cors import CORSMiddleware

origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
) 