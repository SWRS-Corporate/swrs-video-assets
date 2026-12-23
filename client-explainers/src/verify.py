import json, sys, pathlib, subprocess, uuid, urllib.request, re, difflib
root = pathlib.Path(sys.argv[1]); key = pathlib.Path(sys.argv[2]).read_text().strip()
final = root / (sys.argv[3] if len(sys.argv) > 3 else "SWRS_New_Debtor_Entry_Enhancements.mp4")
wav = root / "final_audio.mp3"
subprocess.run(["ffmpeg","-y","-i",str(final),"-vn","-ac","1","-b:a","96k",str(wav)], check=True, capture_output=True)
b = uuid.uuid4().hex
body = (f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n"
        f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n").encode() + wav.read_bytes() + f"\r\n--{b}--\r\n".encode()
req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body,
      headers={"xi-api-key": key, "Content-Type": f"multipart/form-data; boundary={b}"})
text = json.loads(urllib.request.urlopen(req, timeout=300).read())["text"]
(root / "final_transcript.txt").write_text(text)
script = " ".join(s["narration"] for s in json.loads((root/"script.json").read_text())["scenes"])
norm = lambda t: re.sub(r"[^a-z0-9 ]", " ", t.lower()).split()
r = difflib.SequenceMatcher(None, norm(script), norm(text)).ratio()
print("match", round(r*100,1))
print("closing:", text[-260:])
