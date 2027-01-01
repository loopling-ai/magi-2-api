"""MAGI-2 from images and audio it follows. Needs LOOPLING_API_KEY and the requests package.

Up to 10 images, 5 videos and 5 audio files, each a public http(s) URL. MAGI-2 takes no first frame:
an image goes in as a reference, and the prompt says what it is.
The files here are ones we host (two images and a 4-second sound): put your own links in their place.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "magi-2",
        "prompt": "The woman in the first image looks up through the taxi window as the hot-air balloon in the second rises over the street, its burner roaring as in the recording",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/magi-2-api/main/assets/magi-2-taxi-at-dusk.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
        ],
        "reference_audio_urls": ["https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/burner-and-gulls.mp3"],
        "aspect_ratio": "16:9",
        "resolution": "1080p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    if poll.status_code >= 429:  # on a 429 or a 5xx, read again
        time.sleep(5)
        continue
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("taxi.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
