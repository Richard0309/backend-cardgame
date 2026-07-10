from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes_ws import router as ws_router
app = FastAPI(title="ColorMatch Backend")

app.add_middleware(

CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],

)
app.include_router(ws_router)

@app.get("/")
def read_root():
    return {"message": "Motor del juego online y escuchando."}




