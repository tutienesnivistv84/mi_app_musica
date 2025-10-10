from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CLOUDFLARE_BASE_URL = "https://pub-e07bf8f7ac6646168034fec058e4a877.r2.dev/miappmusica/albums"

SONGS = [
    {
        "name": "Phantom of the Opera (2015 Remaster)",
        "url": f"{CLOUDFLARE_BASE_URL}/PhantomoftheOpera(2015Remaster).mp3",
    },
    {
        "name": "Running Free (2015 Remaster)",
        "url": f"{CLOUDFLARE_BASE_URL}/RunningFree(2015Remaster).mp3",
    },
    {
        "name": "Run to the Hills (2015 Remaster)",
        "url": f"{CLOUDFLARE_BASE_URL}/RuntotheHills(2015Remaster).mp3",
    },
]

@app.get("/")
def listar_canciones():
    return {"total_canciones": len(SONGS), "canciones": SONGS}