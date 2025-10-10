from fastapi import FastAPI
import os
import requests
from dotenv import load_dotenv  # 👈 Importa dotenv

# Cargar las variables del archivo .env
load_dotenv()

app = FastAPI()

# Leer las variables desde el .env
R2_ACCOUNT_ID = os.getenv("R2_ACCOUNT_ID")
R2_ACCESS_KEY_ID = os.getenv("R2_ACCESS_KEY_ID")
R2_SECRET_ACCESS_KEY = os.getenv("R2_SECRET_ACCESS_KEY")
R2_BUCKET_NAME = os.getenv("R2_BUCKET_NAME")

# URL pública base del bucket
BASE_URL = f"https://pub-{R2_ACCOUNT_ID}.r2.dev/{R2_BUCKET_NAME}/albums"

@app.get("/")
def listar_canciones():
    canciones = [
        {"titulo": "Phantom of the Opera (2015 Remaster)", "url": f"{BASE_URL}/PhantomoftheOpera(2015Remaster).mp3"},
        {"titulo": "Running Free (2015 Remaster)", "url": f"{BASE_URL}/RunningFree(2015Remaster).mp3"},
        {"titulo": "Run to the Hills (2015 Remaster)", "url": f"{BASE_URL}/RuntotheHills(2015Remaster).mp3"}
    ]
    return {"total_canciones": len(canciones), "canciones": canciones}
    
