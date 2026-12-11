import time
import os

import httpx
from pydantic import BaseModel, Field
from genres import GENRE_PRESETS


class Song(BaseModel):
    title: str
    lyrics: str
    prompt: str
    bpm: int = Field(ge=60, le=180)
    key_scale: str


class Songwriter:
    def __init__(self):
        self.model = os.getenv(
            "OLLAMA_MODEL",
            "qwen3:4b-instruct",
        )
        self.base_url = os.getenv(
            "OLLAMA_URL",
            "http://127.0.0.1:11434",
        ).rstrip("/")

    def write(
        self,
        subject: str,
        genre: str = "Country",
        mood: str = "Funny",
        duration: int = 30,
    ) -> Song:

        instructions = f"""
You are a professional songwriter specializing
in short personalized comedy songs.

Subject: {subject}
Genre: {genre}
Mood: {mood}
Duration: {duration} seconds

Requirements:
- Write original English lyrics.
- Use short lines and natural rhymes.
- Include recognizable personal details.
- Start vocals immediately.
- End with a memorable punchline.
- Use [Verse] and [Chorus] section labels.
- Avoid excessive syllables and awkward rhymes.
- Write approximately {max(2, duration // 5)} lines.
- Musical prompt must describe instrumentation,
  genre, vocal style and clear pronunciation.
- Use a musical key like G Major or C Minor.
"""

        start = time.monotonic()

        response = httpx.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": instructions,
                "stream": False,
                "format": Song.model_json_schema(),
                "keep_alive": "30m",
                "options": {
                    "num_ctx": 2048,
                    "num_predict": 512,
                    "temperature": 0.7,
                },
            },
            timeout=60.0,
        )

        response.raise_for_status()

        song = Song.model_validate_json(
            response.json()["response"]
        )

        preset = GENRE_PRESETS.get(genre.strip().lower())

        if preset:
            song.prompt = preset["prompt"]
            song.bpm = preset["bpm"]
            song.key_scale = preset["key_scale"]

        print(
            f"Songwriting time: "
            f"{time.monotonic() - start:.2f}s"
        )

        return song