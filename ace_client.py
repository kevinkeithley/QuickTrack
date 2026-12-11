import os
import json
import time

import httpx


class AceStepClient:
    def __init__(self, base_url=None):
        self.client = httpx.Client(
            base_url=base_url or os.getenv(
                "ACESTEP_URL",
                "http://127.0.0.1:8001",
            ),
            timeout=30.0,
        )

    def generate(
        self,
        lyrics: str,
        prompt: str,
        duration: int = 30,
        bpm: int = 110,
        key_scale: str = "G Major",
        timeout: int = 120,
    ) -> dict:

        payload = {
            "prompt": prompt,
            "lyrics": lyrics,
            "audio_duration": duration,
            "bpm": bpm,
            "key_scale": key_scale,
            "time_signature": "4",
            "inference_steps": 16,
            "shift": 3.0,
            "batch_size": 1,
            "thinking": True,
            "use_cot_caption": False,
            "use_cot_language": False,
            "vocal_language": "en",
            "audio_format": "wav",
        }

        start = time.monotonic()

        response = self.client.post(
            "/release_task", json=payload
        )
        response.raise_for_status()

        task_id = response.json()["data"]["task_id"]

        while time.monotonic() - start < timeout:
            response = self.client.post(
                "/query_result",
                json={"task_id_list": [task_id]},
            )
            response.raise_for_status()

            result = response.json()["data"][0]

            if result["status"] == 1:
                track = json.loads(result["result"])[0]

                track["audio_url"] = str(
                    self.client.base_url
                ).rstrip("/") + track["file"]

                track["elapsed_seconds"] = round(
                    time.monotonic() - start, 2
                )

                return track

            if result["status"] == 2:
                raise RuntimeError(result["result"])

            time.sleep(0.5)

        raise TimeoutError("Music generation timed out")

    def close(self):
        self.client.close()