from fastapi import FastAPI
from  .database import Base,engine
from .models import Users
from .routers.users import router as users_router
from .routers.events import router as event_router
from .routers.venues import router as venus_router
from .routers.tickets import router as tickets_router
from .routers.orders import router as orders_router


Base.metadata.create_all(engine)

app = FastAPI(title="Event Manager API")
app.include_router(users_router)
app.include_router(event_router)
app.include_router(venus_router)
app.include_router(tickets_router)
app.include_router(orders_router)