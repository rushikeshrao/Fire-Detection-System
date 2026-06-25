from fastapi import FastAPI
from app.routes import auth_routes, alert_routes

app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(alert_routes.router)

@app.get("/")
def home():
    return {"message": "Blind Safety Backend Running"}