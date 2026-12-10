import webbrowser

from ace_client import AceStepClient

ace = AceStepClient()

try:
    track = ace.generate(
        prompt=(
            "Upbeat country comedy song, acoustic guitar, "
            "honky tonk piano, clear male lead vocals"
        ),
        lyrics="""
[Verse]
Down at Mookie's smoking meat
Brisket cooking in the heat
Bourbon bottles lined up tall
Gregg says we should try them all

[Chorus]
Low and slow, that's how we roll
Barbecue is good for the soul
""",
    )

    print(track["generation_info"])
    print(f"Total API time: {track['elapsed_seconds']}s")

    webbrowser.open(track["audio_url"])

finally:
    ace.close()