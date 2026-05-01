import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.database import create_tables, delete_tables

format_logging = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.INFO, format=format_logging)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    await create_tables()
    yield
    logger.info("Shutting down")


app = FastAPI(lifespan=lifespan)
