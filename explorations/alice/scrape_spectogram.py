import csv, io, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import librosa
import numpy as np
import requests

OUT = Path("../../alice/data/spects")
OUT.mkdir(parents=True, exist_ok=True)
existing = {p.stem for p in OUT.glob("*.npy")}

with open("data/lyrics.csv") as f:
    wanted = {r["song_id"].strip() for r in csv.DictReader(f) if r["song_id"].strip()} - existing

songs = {}
with open("../../alice/data/hot100.csv") as f:
    for line in csv.DictReader(f):
        song_id = line["song_id"].strip()
        if song_id in wanted and song_id not in songs:
            songs[song_id] = (line["title"].strip(), line["performer"].strip())

def scrape(item):
    song_id, (title, artist) = item
    try:
        for q in (f'track:"{title}" artist:"{artist}"', f'track:"{title}"'):
            data = requests.get("https://api.deezer.com/search", params={"q": q, "limit": 1}, timeout=20).json().get("data", [])
            if data and data[0].get("preview"):
                mp3 = requests.get(data[0]["preview"], timeout=30).content
                y, sr = librosa.load(io.BytesIO(mp3), sr=22_050)
                mel = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128, hop_length=512), ref=np.max)[:, :1292]
                mel = np.pad(mel, ((0, 0), (0, max(0, 1292 - mel.shape[1]))), constant_values=-80).astype(np.float32)
                np.save(OUT / f"{song_id}.npy", mel)
                print(f"saved {song_id}")
                break
    except Exception as e:
        print(f"failed {song_id}: {e}")
    time.sleep(0.1)

with ThreadPoolExecutor(max_workers=10) as ex:
    list(ex.map(scrape, songs.items()))