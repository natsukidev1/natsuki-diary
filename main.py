from fastapi import FastAPI

app = FastAPI(title="Natsuki's Diary API")

@app.get("/")
def root():
    return {"message": "Bienvenido a Natsuki's Diary"}