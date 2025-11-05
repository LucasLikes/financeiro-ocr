from fastapi import FastAPI
from routes import nlp_routes

app = FastAPI(title="ZetaFin NLP Service")

app.include_router(nlp_routes.router, prefix="/v1")

@app.get("/")
async def root():
    return {"message": "ZetaFin NLP service running!"}
