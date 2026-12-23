import json, sys, pathlib, urllib.request
root = pathlib.Path(sys.argv[1]); keyfile = sys.argv[2]
key = pathlib.Path(keyfile).read_text().strip()
data = json.loads((root / "script.json").read_text())
out = root / "audio"; out.mkdir(exist_ok=True)
VOICE = "hpp4J3VqNfWAUOO0d1Us"
for s in data["scenes"]:
    dst = out / f"{s['id']}.mp3"
    if dst.exists() and dst.stat().st_size > 1000: continue
    body = json.dumps({"text": s["narration"], "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.7, "similarity_boost": 0.75, "style": 0, "speed": 0.96}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
        data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r: dst.write_bytes(r.read())
    print("ok", s["id"], dst.stat().st_size, flush=True)
