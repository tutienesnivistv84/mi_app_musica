from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Permitir conexión desde tu frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# URL pública de tu bucket R2
R2_BASE_URL = "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/"

# Lista de canciones (puedes ampliarla más tarde)
CANCIONES = [
    "PhantomoftheOpera(2015Remaster).mp3",
    "RunningFree(2015Remaster).mp3",
    "RuntotheHills(2015Remaster).mp3"
]


@app.get("/")
def listar_canciones():
    return {
        "total_canciones": len(CANCIONES),
        "canciones": CANCIONES
    }


@app.get("/stream/{nombre}")
def stream_cancion(nombre: str):
    url = f"{R2_BASE_URL}{nombre}"
    respuesta = requests.get(url, stream=True)
    if respuesta.status_code != 200:
        return {"error": "Canción no encontrada"}
    return {
        "stream_url": url
    }