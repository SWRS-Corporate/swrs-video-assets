import json, sys, pathlib, subprocess
root = pathlib.Path(sys.argv[1])
data = json.loads((root / "script.json").read_text())
broll = {"01_hook": root / "broll/hook.mp4", "08_engine": root / "broll/engine.mp4"}
seg = root / "seg"; seg.mkdir(exist_ok=True)
def dur(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]).decode())
AF = "loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=0.6,afade=t=in:d=0.05"
names = []
for s in data["scenes"]:
    a = root / f"audio/{s['id']}.mp3"; slide = root / f"slides/{s['id']}.png"; o = seg / f"{s['id']}.mp4"
    D = dur(a) + 0.6
    b = broll.get(s["id"])
    if b and b.exists():
        bd = min(dur(b), 5.0) - 0.1
        fc = (f"[1:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,trim=0:{bd},setpts=PTS-STARTPTS,format=yuv420p[b];"
              f"[0:v]scale=1920:1080,fps=30,format=yuv420p[s];"
              f"[b][s]xfade=transition=fade:duration=0.6:offset={bd-0.6},trim=0:{D},fade=t=out:st={D-0.25}:d=0.25[v];"
              f"[2:a]{AF}[a]")
        cmd = ["ffmpeg","-y","-loop","1","-t",f"{D}","-i",str(slide),"-i",str(b),"-i",str(a),
               "-filter_complex",fc,"-map","[v]","-map","[a]"]
    else:
        fc = f"[0:v]scale=1920:1080,fps=30,format=yuv420p,fade=t=in:d=0.25,fade=t=out:st={D-0.25}:d=0.25[v];[1:a]{AF}[a]"
        cmd = ["ffmpeg","-y","-loop","1","-t",f"{D}","-i",str(slide),"-i",str(a),"-filter_complex",fc,"-map","[v]","-map","[a]"]
    cmd += ["-t",f"{D}","-c:v","libx264","-preset","veryfast","-crf","20","-r","30","-c:a","aac","-b:a","160k","-ar","44100","-ac","2",str(o)]
    subprocess.run(cmd, check=True, capture_output=True)
    names.append(o); print("seg", s["id"], round(D,1), flush=True)
lst = seg / "list.txt"; lst.write_text("".join(f"file '{n}'\n" for n in names))
final = root / (sys.argv[2] if len(sys.argv) > 2 else "SWRS_New_Debtor_Entry_Enhancements.mp4")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(lst),"-c","copy","-movflags","+faststart",str(final)], check=True, capture_output=True)
print("final", final, round(dur(final),1))
