import os
import zlib
import pandas as pd
import lyricsgenius

# AI disclosure: Claude helped write the Genius search loop and the lyric feature functions

TOKEN = "l6KKnqc_Rd4_14-X8Jwg0upxpOsGsxB1AfviBfvCSf65nFpSXbM7k6XoXhJ-jNgw"
genius = lyricsgenius.Genius(TOKEN, timeout=15, retries=2, remove_section_headers=True)

# Feature functions

# Lempel-Ziv compression ratio (higher = more repetitive)
def lz_ratio(text):
    original = text.encode("utf-8")
    compressed = zlib.compress(original, 9)
    return 1 - len(compressed) / len(original)

# Number of different words divided by total words
def unique_ratio(words):
    return len(set(words)) / len(words)

# Longest word sequence that appears at least twice
def longest_repeat_ngram(words):
    longest = 0
    n = 1
    while n <= len(words) // 2:
        chunks = []
        for i in range(len(words) - n + 1):
            chunks.append(" ".join(words[i:i + n]))
        if len(chunks) == len(set(chunks)): 
            break
        longest = n
        n = n + 1
    return longest

# Walk through 3-word chunks and stop at the first one we've already seen
def words_before_first_repeat(words):
    seen = set()
    for i in range(len(words) - 2):
        chunk = " ".join(words[i:i + 3])
        if chunk in seen:
            return i
        seen.add(chunk)
    return len(words)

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