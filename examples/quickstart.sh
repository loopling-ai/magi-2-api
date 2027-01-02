#!/bin/bash
# Needs LOOPLING_API_KEY, curl and jq.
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
    -H "Authorization: Bearer $LOOPLING_API_KEY") || continue
  case "$R" in *429|*5??) continue ;; esac
  s=$(printf '%s' "${R%???}" | jq -r '.error.message // .status')
done
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: ${s:-$R}"

[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o lighthouse.mp4
