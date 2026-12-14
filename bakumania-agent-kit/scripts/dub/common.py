import json, os, re, uuid, urllib.request, subprocess
HOME = os.path.expanduser("~")
FOOT = f"{HOME}/mnt/Downloads/Bakumania footage"
EL = f"{FOOT}/_top10/el"
DUB = f"{HOME}/work/dub"
raw = open(f"{HOME}/mnt/Downloads/elevenlabs_key.txt").read()
KEY = re.search(r"sk_[A-Za-z0-9]+", raw).group(0)
VOICE = "fNE1qTOBODmQupUQZA6u"
S = json.load(open(f"{FOOT}/_top10/vo_sections.json"))
def dur(p):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip())
def stt_words(path, lang="tha"):
    import subprocess as _sp; data = _sp.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-b:a", "24k", "-f", "mp3", "-"], capture_output=True).stdout or open(path, "rb").read(); b = uuid.uuid4().hex
    parts = [("model_id","scribe_v1"),("language_code",lang),("timestamps_granularity","word")]
    body = b"".join(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode() for k,v in parts)
    body += f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n".encode() + data + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body, method="POST",
        headers={"xi-api-key": KEY, "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=170))
def tts(text, out, model="eleven_multilingual_v2", prev=None, nxt=None, lang=None, settings=None):
    body = {"text": text, "model_id": model, "voice_settings": settings or {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True}}
    if prev: body["previous_text"] = prev
    if nxt: body["next_text"] = nxt
    if lang: body["language_code"] = lang
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), method="POST", headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    open(out, "wb").write(urllib.request.urlopen(req, timeout=180).read())
def quota():
    r = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": KEY}), timeout=30)
    d = json.load(r); return d["character_limit"] - d["character_count"]
