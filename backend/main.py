from fastapi import FastAPI
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"mensaje": "🎶 Bienvenido a tu API de música con Cloudflare R2"}

@app.get("/canciones")
def listar_canciones():
    # Lista de canciones disponibles en tu bucket público R2
    canciones = [
        {
            "titulo": "Phantom of the Opera (2015 Remaster)",
            "url": "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/PhantomoftheOpera(2015Remaster).mp3"
        },
        {
            "titulo": "Running Free (2015 Remaster)",
            "url": "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/RunningFree(2015Remaster).mp3"
        },
        {
            "titulo": "Run to the Hills (2015 Remaster)",
            "url": "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/RuntotheHills(2015Remaster).mp3"
        }
    ]
    return {"total_canciones": len(canciones), "canciones": canciones}
