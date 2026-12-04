from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import usuarios, entradas, estados

app = FastAPI(
    title="Natsuki's Diary API",
    description="API para el diario personal de Natsuki",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router, prefix="/usuarios", tags=["usuarios"])
app.include_router(entradas.router, prefix="/entradas", tags=["entradas"])
app.include_router(estados.router, prefix="/estados", tags=["estados"])

@app.get("/")
def root():
    return {"message": "Bienvenido a Natsuki's Diary"}