"""Narration v2: each sentence voiced separately at 85% speed, joined with real pauses.
Writes audio/s{n}.mp3 and audio/s{n}.json (alignment mapped back onto the full scene text, same shape as before).
Usage: python3 voice.py <key-file>"""
import base64, json, pathlib, re, subprocess, sys, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
KEY = pathlib.Path(sys.argv[1]).read_text().strip()
VOICE, SPEED = 'ij06a3r8J3QeWxHduy0a', 0.85
GAP, GAP_SHORT = 0.6, 0.4            # after a sentence / after a short fragment ("Clean data.")
TEXTS = json.loads((HERE / 'scenes.json').read_text())
TMP = HERE / 'audio' / 'parts'; TMP.mkdir(parents=True, exist_ok=True)

def sentences(text):
    out, pos = [], 0
    for m in re.finditer(r'[^.!?]+[.!?]+(?=\s|$)', text):
        out.append((m.start(), m.group().strip() if m.group().startswith(' ') else m.group()))
    # recompute exact starts (strip leading spaces)
    res = []
    for st, s in out:
        s2 = s.lstrip(); st2 = text.index(s2, st); res.append((st2, s2))
    return res

def tts(text, prev, nxt):
    body = {'text': text, 'model_id': 'eleven_multilingual_v2',
            'voice_settings': {'stability': 0.55, 'similarity_boost': 0.8, 'style': 0.15, 'use_speaker_boost': True, 'speed': SPEED}}
    if prev: body['previous_text'] = prev
    if nxt: body['next_text'] = nxt
    r = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',
                               data=json.dumps(body).encode(), method='POST', headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=180))

def to_wav(mp3, wav):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(mp3), '-ar', '44100', '-ac', '1', str(wav)], check=True)

def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

for n, text in enumerate(TEXTS, 1):
    if (HERE / f"audio/s{n}.mp3").exists(): continue
    sents = sentences(text)
    assert ''.join(s for _, s in sents).replace(' ', '') == text.replace(' ', ''), (n, sents)
    starts_char = [0.0] * len(text); ends_char = [0.0] * len(text)
    t, concat = 0.0, []
    for k, (cst, s) in enumerate(sents):
        d = tts(s, sents[k-1][1] if k else None, sents[k+1][1] if k + 1 < len(sents) else None)
        mp3 = TMP / f's{n}_{k}.mp3'; wav = TMP / f's{n}_{k}.wav'
        mp3.write_bytes(base64.b64decode(d['audio_base64'])); to_wav(mp3, wav)
        al = d['alignment']; L = dur(wav)
        for i, ch in enumerate(al['characters']):
            if cst + i < len(text):
                starts_char[cst + i] = t + al['character_start_times_seconds'][i]
                ends_char[cst + i] = t + al['character_end_times_seconds'][i]
        concat.append(str(wav))
        gap = 0.0
        if k + 1 < len(sents):
            gap = GAP_SHORT if len(s.split()) <= 4 else GAP
            sil = TMP / f'sil_{gap}.wav'
            if not sil.exists():
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(gap), str(sil)], check=True)
            concat.append(str(sil))
            # spaces between sentences take the next sentence's start time
        t += L + gap
    # fill any unmapped characters (spaces between sentences) with the next mapped start
    nxt = t
    for i in range(len(text) - 1, -1, -1):
        if starts_char[i] == 0.0 and i > 0: starts_char[i] = nxt; ends_char[i] = nxt
        else: nxt = starts_char[i]
    lst = TMP / f's{n}.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in concat))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c:a', 'libmp3lame', '-b:a', '160k', str(HERE / f'audio/s{n}.mp3')], check=True)
    (HERE / f'audio/s{n}.json').write_text(json.dumps({'characters': list(text), 'character_start_times_seconds': starts_char, 'character_end_times_seconds': ends_char}))
    print(n, len(sents), 'sentences', round(dur(HERE / f'audio/s{n}.mp3'), 1), 's')
