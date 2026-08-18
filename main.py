from presentation.api.routers import auth,users, asset, audit_log
from fastapi import FastAPI

app = FastAPI(title="Enterprise Asset and Workflow Management Platform")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(asset.router)
app.include_router(audit_log.router)