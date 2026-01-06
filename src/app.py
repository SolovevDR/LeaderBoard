from fastapi import FastAPI

from auth.router import router as router_auth
from redis_connection import init_redis, close_redis
from user.router import router as router_user
from rating.router import router as router_rating
from exceptions.error_handler import add_exception_handler


app = FastAPI(on_startup=[init_redis], on_shutdown=[close_redis])


app.include_router(router_auth)
app.include_router(router_user)
app.include_router(router_rating)

add_exception_handler(app)


@app.get("/")
async def root():
    return
