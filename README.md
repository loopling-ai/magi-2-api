# MAGI-2.5 API and MAGI-2 API

loopling sells the MAGI-2 API pay as you go, with no subscription: <!-- prices:start line model=magi-2 -->$0.0616 a second at 1080p<!-- prices:end -->, sound included, <!-- prices:start below model=magi-2 -->23%<!-- prices:end --> below Sand.ai's own real-time price. MAGI-2.5 costs <!-- prices:start line model=magi-2.5 -->$0.0770 a second at 1080p<!-- prices:end -->, on the same key.

**Sand.ai's model, at 1080p, every clip with sound.**
MAGI-2 by REST API: a prompt, or a prompt with images, videos and audio it follows, in; a 1080p MP4 out. One key, three calls.

[Get a key](https://loopling.ai/developers/keys) · [Model page](https://loopling.ai/developers/models/magi-2) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

## Made with MAGI-2

<a href="https://loopling.ai/developers/models/magi-2"><img src="assets/magi-2-taxi-at-dusk.webp" width="640" alt="A woman in a taxi at dusk, holding back tears. Made with MAGI-2. Footage: Sand.ai"></a>

**Tears in a taxi at dusk.** Made with MAGI-2. Footage: Sand.ai. It plays on the [MAGI-2 page](https://loopling.ai/developers/models/magi-2). Sand.ai published no prompt for it, so none is shown here. The still is Sand.ai's and is not covered by this repository's MIT license.

## MAGI-2.5 or MAGI-2: what differs?

| | MAGI-2.5 | MAGI-2 |
| --- | --- | --- |
| `model` | `magi-2.5` | `magi-2` |
| Per second at 1080p | <!-- prices:start rate model=magi-2.5 resolution=1080p -->$0.0770<!-- prices:end --> | <!-- prices:start rate model=magi-2 resolution=1080p -->$0.0616<!-- prices:end --> |
| Per second with a reference video | <!-- prices:start line model=magi-2.5 rate=with_video -->$0.0920 a second at 1080p<!-- prices:end --> | <!-- prices:start line model=magi-2 rate=with_video -->$0.0736 a second at 1080p<!-- prices:end --> |
| References in one clip | Up to 70: 50 images, 10 videos and 10 audio | Up to 20: 10 images, 5 videos and 5 audio |
| Every price and limit | [MAGI-2.5](https://loopling.ai/developers/models/magi-2.5) | [MAGI-2](https://loopling.ai/developers/models/magi-2) |

Both make clips of 4–30 seconds at 1080p, always with sound, from text or from references. Neither takes a first or last frame. The code below runs on both: send `"model": "magi-2.5"` in place of `"model": "magi-2"`.

## MAGI-2 API price per second

<!-- prices:start official models=magi-2 -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| MAGI-2 | 1080p | $0.0800 | $0.0616 | 23% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027; the official prices from the makers' own pages.
<!-- prices:end -->

A 5-second clip: <!-- prices:start clip5 model=magi-2 -->$0.31 at 1080p<!-- prices:end -->. An image or audio reference adds nothing. With a reference video, the clip costs <!-- prices:start line model=magi-2 rate=with_video -->$0.0736 a second at 1080p<!-- prices:end -->; the reference's own seconds are not billed.

What a video costs, from 5 seconds to a minute, and the official price per second beside ours: [MAGI-2 API pricing](https://loopling.ai/developers/guides/magi-2-api-pricing).

## At a glance

| | MAGI-2 |
| --- | --- |
| `model` | `magi-2` |
| Length | 4–30 s, whole seconds, one take |
| Resolution | `1080p` only (also when you leave it out) |
| Frame | 25 fps |
| Aspect ratio | `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| Starts from | Text, or text with references |
| References | Up to 20: 10 images, 5 videos and 5 audio. Each video or sound 2–30 s; videos 30 s in all and at most twice the clip's length, audio 30 s in all |
| Prompt | Always required, up to <!-- prices:start chars model=magi-2 -->15,000<!-- prices:end --> characters |
| Sound | In every clip |

## What it does not take

- **No first or last frame.** `first_frame_url` is refused: send the image in `reference_image_urls` instead.
- **No silent clips.** Leave `generate_audio` out, or send `true`: `false` is refused.
- **No `adaptive` ratio.** Send one of the six fixed ratios (`unsupported_aspect_ratio`).
- **No 480p, 720p or 4K.** `1080p` only.
- **No edit, no extend, no draft.** MAGI-2 renders new clips only.

## Quickstart

### MAGI-2 in Claude Code, Codex and Cursor

Add our MCP server, sign in with your browser, and ask for a clip in the chat, from words or from your own picture. You need no API key, only one top-up, from $10.

Claude Code: run this in a terminal, then type `/mcp` in Claude Code, pick loopling and sign in.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp
```

Codex: run this in a terminal, then sign in on the page it opens.

```bash
codex mcp add loopling --url https://loopling.ai/mcp
```

Cursor, Gemini CLI, Claude's chat, and how to set what each may spend: [video generation MCP server](https://github.com/loopling-ai/video-generation-mcp).

### MAGI-2 from your own code

You need a loopling account with one completed top-up, then a key from [API keys](https://loopling.ai/developers/keys). Set it as `LOOPLING_API_KEY`.

### curl

It submits, prints the id, reads the status every 5 seconds, then saves the MP4. After a 429, a 5xx or a lost connection it reads again. It needs `curl` and `jq`. Stopped it early? The clip is still made: [read it by its id](https://loopling.ai/developers/docs/get-video-generation).

```bash
R=$(curl -sS https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "magi-2",
    "prompt": "A lighthouse keeper climbs the spiral stair at dusk; the lamp wakes above him and the sea answers",
    "aspect_ratio": "16:9",
    "resolution": "1080p",
    "duration": 10
  }')
ID=$(printf '%s' "$R" | jq -r '.id // empty')
echo "${ID:-$R}"

s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  R=$(curl -sS -w '%{http_code}' https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY")
  case "$R" in *429|*5??) continue ;; esac
  s=$(printf '%s' "${R%???}" | jq -r '.error.message // .status')
  s=${s:-running}
done

[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o lighthouse.mp4
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: $s"
```

### Python

```python
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

# 1. Submit
res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "magi-2",
        "prompt": "A lighthouse keeper climbs the spiral stair at dusk; the lamp wakes above him and the sea answers",
        "aspect_ratio": "16:9",
        "resolution": "1080p",
        "duration": 10,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

# 2. Poll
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

# 3. Download. The link is valid for 7 days.
with open("lighthouse.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

### Node

Node 18 or later. No package to install.

```javascript
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const key = process.env.LOOPLING_API_KEY
if (!key) throw new Error('Set LOOPLING_API_KEY first.')
const headers = { Authorization: `Bearer ${key}` }

// 1. Submit
const res = await fetch(API, {
  method: 'POST',
  headers: { ...headers, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'magi-2',
    prompt: 'A lighthouse keeper climbs the spiral stair at dusk; the lamp wakes above him and the sea answers',
    aspect_ratio: '16:9',
    resolution: '1080p',
    duration: 10,
  }),
})
const generation = await res.json()
if (!res.ok) throw new Error(generation.error?.message ?? `HTTP ${res.status}`)
console.log('Submitted', generation.id)

// 2. Poll
let gen
for (;;) {
  const poll = await fetch(`${API}/${generation.id}`, { headers })
  if (poll.status >= 429) { // on a 429 or a 5xx, read again
    await new Promise((r) => setTimeout(r, 5000))
    continue
  }
  gen = await poll.json()
  if (!poll.ok) throw new Error(gen.error?.message ?? `HTTP ${poll.status}`)
  if (gen.status === 'succeeded') break
  if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
  await new Promise((r) => setTimeout(r, 5000))
}

// 3. Download. The link is valid for 7 days.
const file = await fetch(gen.video.url)
await fs.promises.writeFile('lighthouse.mp4', Buffer.from(await file.arrayBuffer()))
```

### Images and audio it follows, in Python

Up to 10 images, 5 videos and 5 audio files, each a public `http` or `https` URL. Name them from the prompt: "the first image", "the recording".

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 5 seconds at 1080p: <!-- prices:start cost model=magi-2 resolution=1080p seconds=5 -->$0.31<!-- prices:end -->. The two images and the sound are files we host; put your own links in their place.

## Examples

The same code as files: [`quickstart.sh`](examples/quickstart.sh), [`quickstart.py`](examples/quickstart.py), [`quickstart.mjs`](examples/quickstart.mjs) and [`references_to_video.py`](examples/references_to_video.py).

## Questions

### Is there a MAGI-2.5 API?

Yes. On the loopling API its model id is `magi-2.5`, at <!-- prices:start line model=magi-2.5 -->$0.0770 a second at 1080p<!-- prices:end -->, sound included. No waitlist and no contract. Step by step: [MAGI-2.5 API access](https://loopling.ai/developers/guides/magi-2.5-api-access). What a clip costs, from 5 to 30 seconds: [MAGI-2.5 API pricing](https://loopling.ai/developers/guides/magi-2.5-api-pricing).

### What is MAGI-2?

MAGI-2 is Sand.ai's video model. It turns text, or text with up to 20 references, into one take of 4–30 seconds at 1080p, always with sound. On the loopling API, its model id is `magi-2`.

### What does the MAGI-2 API cost per second?

MAGI-2 costs <!-- prices:start line model=magi-2 -->$0.0616 a second at 1080p<!-- prices:end -->, sound included. Only the clip's own seconds are billed: its image and audio references add nothing, and with a reference video they cost <!-- prices:start line model=magi-2 rate=with_video -->$0.0736 a second at 1080p<!-- prices:end -->.

### How much below the official price is MAGI-2 on loopling?

<!-- prices:start below model=magi-2 -->23%<!-- prices:end --> below Sand.ai's real-time price, without a reference video: [both prices side by side](#magi-2-api-price-per-second). With one, the gap is smaller.

### What does a 5-second, 10-second or 30-second MAGI-2 video cost?

A 5-second clip costs <!-- prices:start clip model=magi-2 seconds=5 -->$0.31 at 1080p<!-- prices:end -->. A 10-second clip costs <!-- prices:start clip model=magi-2 seconds=10 -->$0.62 at 1080p<!-- prices:end -->. A 30-second clip costs <!-- prices:start clip model=magi-2 seconds=30 -->$1.85 at 1080p<!-- prices:end -->.

### What does $10 buy?

About <!-- prices:start buys model=magi-2 usd=10 -->162 seconds at 1080p<!-- prices:end -->. $10 is the smallest top-up.

### How do I get a MAGI-2 API key?

Sign in at [loopling.ai](https://loopling.ai/developers/keys) with Google or an emailed link, make one top-up, and create a key. No waitlist and no contract. Then send `"model": "magi-2"` to `POST /v1/video/generations`. Step by step: [MAGI-2 API access](https://loopling.ai/developers/guides/magi-2-api-access).

### Can MAGI-2 start from an image?

Yes, as a reference: send it in `reference_image_urls` and say in the prompt what it is. `first_frame_url` is refused.

### Which resolutions does MAGI-2 render?

`1080p` only, at 25 fps, in six fixed aspect ratios from `21:9` to `9:16`.

### How long can a MAGI-2 clip be?

4 to 30 seconds, in whole seconds. Send the length as `duration`.

### Can I turn the sound off?

No. Every MAGI-2 clip has sound, and `generate_audio: false` is refused.

### Can MAGI-2 edit or extend a clip?

No. It makes new clips only. Seedance 2.6 does both, on the same key: [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api).

### Can I call MAGI-2 from Python or ComfyUI?

Yes. From Python, send `POST /v1/video/generations` with `"model": "magi-2"` and poll the id it returns: the [Python quickstart](#python) above is the whole script, and the [Python guide](https://loopling.ai/developers/docs/python) has more. In ComfyUI, the loopling Video nodes ([comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video)) list `magi-2` in their model dropdown and run on the same API key.

### Is MAGI-2 on OpenRouter?

No: [OpenRouter's list of video models](https://openrouter.ai/api/v1/videos/models) does not hold it. Code written for OpenRouter runs here: send the same request to `https://loopling.ai/v1/videos`, with a loopling key and `"model": "magi-2"`. [Step by step](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/openrouter-video-generation-alternative.md).

### Can I keep my fal code with MAGI-2?

Yes. Change the address and the key. The model keeps its name. [From fal](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/fal-ai-alternative-for-video-generation.md)

## What you don't pay for

- A failed generation. It reads `failed` with `ink_charged: 0`.
- A deposit or a processing fee.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept until you delete them.

## Same key, other models

<!-- prices:start siblings self=magi-2 -->
| Model | `model` | From, per second | Length | Code |
| --- | --- | ---: | --- | --- |
| Wan 3.0 | `wan-3.0` | $0.0770 at 720p | 4–15 s | [Model page](https://loopling.ai/developers/models/wan-3.0) |
| MAGI-2.5 | `magi-2.5` | $0.0770 at 1080p | 4–30 s | [Model page](https://loopling.ai/developers/models/magi-2.5) |
| PixVerse V7 | `pixverse-v7` | $0.0270 at 480p | 4–60 s | [pixverse-v7-api](https://github.com/loopling-ai/pixverse-v7-api) |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | $0.0535 at 720p | 3–15 s | [Model page](https://loopling.ai/developers/models/omni-1.2-flash) |
| Seedance 2.6 | `seedance-2.6` | $0.1690 at 720p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 at 480p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Muse Video 2 | `muse-video-2` | $0.0616 at 720p | 4–30 s | [muse-video-2-api](https://github.com/loopling-ai/muse-video-2-api) |
| Kling 4.5 | `kling-4.5` | $0.0295 at 480p | 3–45 s | [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api) |
| Kling 4.0 | `kling-4.0` | $0.0905 at 720p | 4–30 s | [kling-4.0-api](https://github.com/loopling-ai/kling-4.0-api) |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| HappyWan | `happywan` | $0.0385 at 480p | 2–45 s | [happywan-api](https://github.com/loopling-ai/happywan-api) |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.5 | `seedance-2.5` | $0.0775 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.0 | `seedance-2.0` | $0.0541 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0375 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |

All of them as ComfyUI nodes: [comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video). The finished film from your script or a brief, on the same key: [loopling 1.1](https://github.com/loopling-ai/ai-film-generator-api). From [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027.
<!-- prices:end -->

Images on the same key: Google's Nano Banana 3, from a prompt or up to 14 images of yours, at 1K, 2K or 4K: [nano-banana-3-api](https://github.com/loopling-ai/nano-banana-3-api).

---

loopling is an independent API provider, not affiliated with the models' makers.
