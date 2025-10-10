from fastapi import FastAPI
import os
import requests
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = FastAPI()

# Variables de entorno de Cloudflare R2
R2_BUCKET_URL = os.getenv("R2_BUCKET_URL")
R2_ACCESS_KEY_ID = os.getenv("R2_ACCESS_KEY_ID")
R2_SECRET_ACCESS_KEY = os.getenv("R2_SECRET_ACCESS_KEY")

@app.get("/")
def home():
    return {"mensaje": "🎶 Bienvenido a tu API de música con Cloudflare R2"}

@app.get("/canciones")
def listar_canciones():
    try:
        # Listado de canciones dentro del bucket
        response = requests.get(f"{R2_BUCKET_URL}")
        if response.status_code != 200:
            return {"error": "No se pudo acceder al bucket", "status": response.status_code}
        
        # Aquí podrías conectar con Cloudflare R2 directamente mediante su API
        # Para esta versión básica simulamos que los archivos están accesibles en:
        canciones = [
            "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/PhantomoftheOpera(2015Remaster).mp3",
            "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/RunningFree(2015Remaster).mp3",
            "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums/RuntotheHills(2015Remaster).mp3"
        ]
        return {"total_canciones": len(canciones), "canciones": canciones}

    except Exception as e:
        return {"error": str(e)}
    
