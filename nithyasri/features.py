import zlib

# Lyric feature functions used by fetch_lyrics.py and Prelim_Work.ipynb
# AI disclosure: Claude helped write these functions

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