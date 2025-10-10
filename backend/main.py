from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import requests
from io import BytesIO

app = FastAPI()

# Permitir acceso desde tu frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# URL pública de tu bucket Cloudflare R2
R2_BASE_URL = "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/"

# Lista de canciones manual (por ahora)
songs = [
    "PhantomoftheOpera(2015Remaster).mp3",
    "RunningFree(2015Remaster).mp3",
    "RuntotheHills(2015Remaster).mp3"
]

@app.get("/")
def listar_canciones():
    return {"total_canciones": len(songs), "canciones": songs}

@app.get("/stream/{nombre_cancion}")
def reproducir_cancion(nombre_cancion: str):
    """
    Carga la canción directamente desde Cloudflare R2 y la transmite al navegador.
    """
    url = R2_BASE_URL + nombre_cancion
    r = requests.get(url, stream=True)
    if r.status_code != 200:
        return {"error": "No se pudo cargar la canción desde R2"}

    return StreamingResponse(BytesIO(r.content), media_type="audio/mpeg")