import time
import webbrowser

from ace_client import AceStepClient
from songwriter import Songwriter

writer = Songwriter()
ace = AceStepClient()

try:
    subject = input("Song inspiration: ")
    genre = input("Genre: ")
    mood = input("Mood: ")

    start = time.monotonic()

    song = writer.write(
        subject=subject,
        genre=genre,
        mood=mood,
        duration=30,
    )

    print("\n--- GENERATED SONG ---")
    print(song.model_dump_json(indent=2))
    print("\nGenerating music...\n")

    track = ace.generate(
        lyrics=song.lyrics,
        prompt=song.prompt,
        bpm=song.bpm,
        key_scale=song.key_scale,
        duration=30,
    )

    print(track["generation_info"])
    print(
        f"Total processing time: "
        f"{time.monotonic() - start:.2f}s"
    )

    webbrowser.open(track["audio_url"])

finally:
    ace.close()