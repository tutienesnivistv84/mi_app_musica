from fastapi import FastAPI
from fastapi.responses import RedirectResponse, JSONResponse
import requests

app = FastAPI()

# ✅ URL pública de tu bucket Cloudflare R2
BASE_R2_URL = "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/"

# Lista de canciones
CANCIONES = [
    "PhantomoftheOpera(2015Remaster).mp3",
    "RunningFree(2015Remaster).mp3",
    "RuntotheHills(2015Remaster).mp3"
]

@app.get("/")
def listar_canciones():
    """Devuelve un JSON con todas las canciones disponibles."""
    return JSONResponse({
        "total_canciones": len(CANCIONES),
        "canciones": CANCIONES
    })

@app.get("/stream/{nombre}")
def stream_cancion(nombre: str):
    """Redirige a la URL pública de Cloudflare R2 para reproducir la canción."""
    url = f"{BASE_R2_URL}{nombre}"
    return RedirectResponse(url)
    
