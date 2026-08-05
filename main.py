from presentation.api.routers import auth,users, asset
from fastapi import FastAPI

app = FastAPI(title="Enterprise Asset and Workflow Management Platform")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(asset.router)