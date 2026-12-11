import time
import os
from pathlib import Path
from threading import Lock
from uuid import uuid4

import httpx
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ace_client import AceStepClient
from songwriter import Songwriter

app = FastAPI(title="QuickTrack")

ROOT = Path(__file__).resolve().parent
SONGS = Path(os.getenv(
    "SONGS_DIR",
    str(ROOT / "songs"),
))
SONGS.mkdir(parents=True, exist_ok=True)

app.mount("/songs", StaticFiles(directory=SONGS))
generation_lock = Lock()


class SongRequest(BaseModel):
    subject: str = Field(min_length=1, max_length=1000)
    genre: str = "Country"
    mood: str = "Funny"


@app.get("/")
def home():
    return FileResponse(ROOT / "index.html")


@app.post("/api/generate")
def generate(request: SongRequest):
    with generation_lock:
        start = time.monotonic()

        writer = Songwriter()
        ace = AceStepClient()

        try:
            song = writer.write(
                subject=request.subject,
                genre=request.genre,
                mood=request.mood,
                duration=30,
            )

            track = ace.generate(
                lyrics=song.lyrics,
                prompt=song.prompt,
                bpm=song.bpm,
                key_scale=song.key_scale,
                duration=30,
            )

            filename = f"{uuid4()}.wav"

            audio = httpx.get(
                track["audio_url"], timeout=30
            )
            audio.raise_for_status()

            (SONGS / filename).write_bytes(audio.content)

            return {
                "title": song.title,
                "lyrics": song.lyrics,
                "audio_url": f"/songs/{filename}",
                "elapsed": round(
                    time.monotonic() - start, 2
                ),
            }

        finally:
            ace.close()