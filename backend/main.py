from fastapi import FastAPI
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"mensaje": "🎶 Bienvenido a tu API de música con Firebase Storage"}

@app.get("/canciones")
def listar_canciones():
    canciones = [
        {
            "titulo": "Phantom of the Opera (2015 Remaster)",
            "url": "https://firebasestorage.googleapis.com/v0/b/miappmusica-e6ca2.firebasestorage.app/o/PhantomoftheOpera(2015Remaster).mp3?alt=media&token=8ff9043f-dfec-4e57-bd59-47d968b34275"
        },
        {
            "titulo": "Running Free (2015 Remaster)",
            "url": "https://firebasestorage.googleapis.com/v0/b/miappmusica-e6ca2.firebasestorage.app/o/RunningFree(2015Remaster).mp3?alt=media&token=5ed46901-0cbc-4eca-92c2-3f361978e542"
        }
        // Si tienes más, los agregas en el mismo formato
    ]
    return {"total_canciones": len(canciones), "canciones": canciones}