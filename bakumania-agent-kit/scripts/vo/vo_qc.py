#!/usr/bin/env python3
# Generate each VO section with eleven_v3, transcribe it with Scribe, and keep only takes whose
# Thai transcript matches the script well (v3 sometimes renders Thai with a heavy foreign accent).
import difflib, json, os, re, sys, time, uuid, urllib.request
HOME = os.path.expanduser("~")
D = f"{HOME}/mnt/Downloads/Bakumania footage/_top10"; EL = f"{D}/el"; TK = f"{EL}/takes"; os.makedirs(TK, exist_ok=True)
raw = open(f"{HOME}/mnt/Downloads/elevenlabs_key.txt").read()
KEY = re.search(r"sk_[A-Za-z0-9]+", raw).group(0)
VOICE = "fNE1qTOBODmQupUQZA6u"
secs = json.load(open(f"{D}/vo_sections.json"))
log = json.load(open(f"{TK}/qc.json")) if os.path.exists(f"{TK}/qc.json") else {}
thai = lambda s: re.sub(r"[^฀-๿]", "", s)

def tts(text, out, lang):
    body = {"text": text, "model_id": "eleven_v4", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
    if lang: body["language_code"] = "th"
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), method="POST", headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    open(out, "wb").write(urllib.request.urlopen(req, timeout=120).read())

def stt(path):
    data = open(path, "rb").read(); b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n--{b}\r\nContent-Disposition: form-data; name=\"language_code\"\r\n\r\ntha\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n").encode() + data + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body, method="POST",
        headers={"xi-api-key": KEY, "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=60)).get("text", "")

t0 = time.time(); budget = float(sys.argv[1]); keys = sys.argv[2:] or list(secs)
for k in keys:
    if os.path.exists(f"{EL}/vo_{k}.mp3"): continue
    L = log.setdefault(k, [])
    while len(L) < 4 and time.time() - t0 < budget:
        n = len(L); out = f"{TK}/{k}_{n}.mp3"
        lang = True
        try: tts(secs[k], out, lang)
        except urllib.error.HTTPError as e:
            if e.code == 400: tts(secs[k], out, False); lang = False
            else: raise
        txt = stt(out); score = difflib.SequenceMatcher(None, thai(secs[k]), thai(txt), autojunk=False).ratio()
        L.append({"take": out, "score": round(score, 3), "lang": lang, "stt": txt[:160]})
        json.dump(log, open(f"{TK}/qc.json", "w"), ensure_ascii=False, indent=1)
        print(k, n, round(score, 3), txt[:70], flush=True)
        if score >= 0.72: break
    if L and (L[-1]["score"] >= 0.72 or len(L) >= 4):
        best = max(L, key=lambda x: x["score"])
        os.system(f'cp "{best["take"]}" "{EL}/vo_{k}.mp3"'); print("KEEP", k, best["score"], flush=True)
    if time.time() - t0 >= budget: break
