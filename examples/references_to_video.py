"""MAGI-2 from images and audio it follows. Needs LOOPLING_API_KEY and the requests package.

Up to 10 images, 5 videos and 5 audio files, each a public http(s) URL. MAGI-2 takes no first frame:
an image goes in as a reference, and the prompt says what it is.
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
        "prompt": "The dancer in the first image crosses the empty theatre in the second, in time with the track",
        "reference_image_urls": ["https://example.com/dancer.png", "https://example.com/theatre.png"],
        "reference_audio_urls": ["https://example.com/track.mp3"],
        "aspect_ratio": "9:16",
        "resolution": "1080p",
        "duration": 8,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("dancer.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
