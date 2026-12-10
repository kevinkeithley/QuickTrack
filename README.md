
# QuickTrack

**Turn a moment into a song.**

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Inference](https://img.shields.io/badge/inference-local-orange)

QuickTrack is a self-hosted AI music generation
application that turns everyday observations into
personalized songs in seconds.

Enter a description, select a musical genre and mood,
and QuickTrack writes original lyrics, generates vocals
and instrumentation, and automatically plays the
finished song through your browser.

All AI inference runs locally. No paid cloud APIs or
subscriptions are required.

## Motivation

QuickTrack started with a simple question:

Could I pull out my phone, describe something funny
about a person or situation, and hear a personalized
song through a Bluetooth speaker within 15 seconds?

The result is a mobile-first application that
orchestrates multiple local AI models into a single
music generation pipeline.

## Features

- Automated songwriting using a local language model
- GPU-accelerated music and vocal generation
- Structured LLM outputs with Pydantic validation
- Curated musical genre presets
- Mobile-friendly web interface
- Automatic browser audio playback
- Persistent local WAV storage
- Concurrent request serialization
- No external inference services

## Architecture

```mermaid
flowchart TD
    A[Mobile or Desktop Browser] --> B[FastAPI Backend]
    B --> C[Ollama - Qwen3 4B]
    C --> D[Structured Song Specification]
    D --> E[Genre Presets]
    E --> F[ACE-Step 1.5 Turbo]
    F --> G[Generated WAV Audio]
    G --> H[Local Song Storage]
    H --> I[Browser Audio Playback]
    I --> J[Bluetooth Speaker]
```

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python / FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Songwriting | Ollama / Qwen3 4B Instruct |
| Music generation | ACE-Step 1.5 |
| Validation | Pydantic |
| HTTP client | HTTPX |
| Package management | uv |
| Audio | 48 kHz WAV |

## Performance

Development benchmarks measured on an
NVIDIA RTX 3090 Ti with 24 GB VRAM.

| Benchmark | Time |
|---|---:|
| ACE-Step Turbo, thinking disabled | 1.15s |
| ACE-Step Turbo, thinking enabled | 5.12s |
| ACE-Step XL Turbo | 3.33s |
| Integrated songwriting and music generation | 4.52s |
| Complete desktop web generation | 4.91s |

All benchmarks used 30-second songs.

These are individual observed results, not averages
or guaranteed performance. Models were already loaded.
Desktop web latency excludes the time required for
mobile network transfer and actual playback.

XL Turbo demonstrated inconsistent vocal intelligibility
during initial testing, so the standard Turbo model
is currently preferred.

## Requirements

- Python 3.11+
- uv
- Ollama
- ACE-Step 1.5
- CUDA-compatible NVIDIA GPU recommended

The application was developed and tested on Windows 11
with an RTX 3090 Ti. Lower-memory GPU configurations
and other operating systems have not yet been validated.

## Installation

### 1. Install ACE-Step

Follow the official installation instructions:

https://github.com/ACE-Step/ACE-Step-1.5

Start the ACE-Step API server.

The tested PowerShell configuration is:

```powershell
$env:ACESTEP_CONFIG_PATH = "acestep-v15-turbo"
$env:ACESTEP_LM_MODEL_PATH = "acestep-5Hz-lm-0.6B"
$env:ACESTEP_NO_INIT = "false"

uv run acestep-api
```

The server should be available at:

http://127.0.0.1:8001

### 2. Install Ollama

https://ollama.com/

Download the songwriting model:

```bash
ollama pull qwen3:4b-instruct
```

Ensure the Ollama API is running at:

http://127.0.0.1:11434

### 3. Install QuickTrack

```bash
git clone https://github.com/kevinkeithley/QuickTrack.git
cd QuickTrack
uv sync
```

### 4. Start QuickTrack

```bash
uv run uvicorn main:app --host 127.0.0.1 --port 8080
```

Open:

http://localhost:8080

### 5. Mobile Access

To access QuickTrack from another device on a
trusted private network:

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8080
```

Navigate to the host computer's local IP address
using port 8080.

An inbound firewall rule may be required.

QuickTrack does not currently implement authentication.
Do not expose it directly to the public internet.

## Project Structure

```text
QuickTrack/
├── ace_client.py
├── songwriter.py
├── genres.py
├── main.py
├── index.html
├── test_generation.py
├── test_quicktrack.py
├── pyproject.toml
├── uv.lock
└── songs/
```

Generated audio is stored locally in `songs/`
and excluded from version control.

## Testing

With ACE-Step and Ollama running:

```bash
uv run python test_generation.py
uv run python test_quicktrack.py
```

These are interactive integration checks rather than
an automated unit test suite.

## Current Limitations

- Fixed 30-second song duration
- Variable genre and lyric adherence
- English lyrics only
- No authentication
- No persistent song metadata database
- No automated quality assessment
- Browser autoplay behavior may vary

## Roadmap

- [x] Local AI music generation
- [x] Automated songwriting
- [x] Mobile web interface
- [x] Automatic browser playback
- [x] Local audio storage
- [x] Desktop generation under 15 seconds
- [ ] Secure remote access
- [ ] Installable progressive web application
- [ ] Song history and replay
- [ ] Configurable song duration
- [ ] Expanded genre presets
- [ ] Improved songwriting and lyric adherence
- [ ] Automatic lyric quality assessment
- [ ] Automated tests and continuous integration
- [ ] Persistent service startup

## Acknowledgments

QuickTrack builds on the work of:

- [ACE-Step](https://github.com/ACE-Step/ACE-Step-1.5)
- [Ollama](https://ollama.com/)
- [Qwen](https://github.com/QwenLM)
- [FastAPI](https://fastapi.tiangolo.com/)
- [uv](https://github.com/astral-sh/uv)

## License

MIT License for the QuickTrack application code.

Third-party models and dependencies remain subject
to their respective licenses.

## Preview

<img src="docs/images/mobile-interface.jpg"
     alt="QuickTrack mobile interface"
     width="350">