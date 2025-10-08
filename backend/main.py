from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import os, urllib.parse

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MUSIC_DIR = Path("E:/musica")  # Carpeta raíz de tus canciones

def list_songs():
    canciones = []
    for root, dirs, files in os.walk(MUSIC_DIR):
        for file in files:
            if file.lower().endswith(".mp3"):
                # Crear ruta relativa desde MUSIC_DIR
                full_path = Path(root) / file
                rel_path = full_path.relative_to(MUSIC_DIR).as_posix()
                canciones.append(rel_path)
    return canciones

@app.get("/")
def get_songs():
    return {"total_canciones": len(list_songs()), "canciones": list_songs()}

@app.get("/stream/{song_path:path}")
def stream_song(song_path: str):
    song_path = urllib.parse.unquote(song_path)
    full_path = MUSIC_DIR / song_path
    if full_path.exists():
        return FileResponse(full_path)
    return {"error": "Canción no encontrada"}

@app.get("/cover/{cover_path:path}")
def get_cover(cover_path: str):
    cover_path = urllib.parse.unquote(cover_path)
    full_path = MUSIC_DIR / cover_path
    if full_path.exists():
        return FileResponse(full_path)
    return {"error": "Portada no encontrada"}
