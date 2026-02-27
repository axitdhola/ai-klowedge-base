from fastapi import FastAPI
import os

app = FastAPI(title="Knowledge Server API")

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Knowledge Server API",
        "db_url_configured": "DATABASE_URL" in os.environ
    }
