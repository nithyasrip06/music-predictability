import os
import pandas as pd
import lyricsgenius
from features import lz_ratio, unique_ratio, longest_repeat_ngram, words_before_first_repeat

# AI disclosure: Claude helped write the Genius search loop and the lyric feature functions

TOKEN = "PASTE_TOKEN_HERE"
genius = lyricsgenius.Genius(TOKEN, timeout=15, retries=2, remove_section_headers=True)

# Load sample.csv file
sample = pd.read_csv("sample.csv")
out_path = "lyric_features.csv"

# Skip songs already saved from an earlier run
if os.path.exists(out_path):
    done = pd.read_csv(out_path)
else:
    done = pd.DataFrame(columns=["song_id"])

done_ids = list(done["song_id"])
rows = []

# Get lyrics and compute features for each song
for i in range(len(sample)):
    row = sample.iloc[i]
    song_id = row["song_id"]
    title = row["title"]
    artist = row["clean_artist"]

    if song_id in done_ids:
        continue

    try:
        song = genius.search_song(title, artist)
    except Exception as error:
        print("Error:", title, error)
        song = None

    if song is None or len(song.lyrics.split()) == 0:
        rows.append({"song_id": song_id, "matched": 0})
        print("No match:", title)
    else:
        text = song.lyrics.lower()
        words = text.split()
        rows.append({
            "song_id": song_id,
            "matched": 1,
            "genius_title": song.title,
            "genius_artist": song.artist,
            "lz_ratio": lz_ratio(text),
            "word_count": len(words),
            "unique_ratio": unique_ratio(words),
            "longest_repeat_ngram": longest_repeat_ngram(words),
            "words_before_first_repeat": words_before_first_repeat(words),
            "title_count": text.count(title.lower()),
        })
        print("Got:", title)

done = pd.concat([done, pd.DataFrame(rows)])
done.to_csv(out_path, index=False)
print("Finished. Match rate:", done["matched"].mean())