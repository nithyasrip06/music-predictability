import csv
import pandas as pd
import os
import random
import time
from urllib.error import HTTPError, URLError

from bs4 import BeautifulSoup
from pydantic import BaseModel, HttpUrl, Field

import re
import unicodedata

df = pd.read_csv('data/hot100.csv')

NUM_SONGS_EACH_DECADE = 1_000
DECADES = {str(int(week[:4]) // 10 * 10): 0 for week in df["chart_week"]} # maps decade -> num seen
DEST = 'data/lyrics.csv'
PROXIES = [proxy.strip() for proxy in os.environ.get("GENIUS_PROXIES", "").split(",") if proxy.strip()]
USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36",
]
REQUEST_DELAY_MEAN = 0.2
REQUEST_DELAY_STD = 0.1

def get_decade(chart_week: str) -> str:
    return str(int(chart_week[:4]) // 10 * 10)

class SongData(BaseModel):
    url: HttpUrl
    lyrics: str = Field(..., description="Cleaned song lyrics text")

def generate_genius_slug(artist: str, song: str) -> str:
    def clean_string(text: str) -> str:
        text = text.lower()
        text = unicodedata.normalize('NFD', text).encode('ascii', 'ignore').decode('utf-8')
        return text.replace(" ", "-")

    artist_slug = clean_string(artist)
    song_slug = clean_string(song)
    
    artist_slug = artist_slug.capitalize()
    
    return f"https://genius.com/{artist_slug}-{song_slug}-lyrics"

def get_schema(slug: str, user_agent: str, proxy: str | None = None) -> SongData:
    from urllib.request import ProxyHandler, Request, build_opener, urlopen

    request = Request(slug, headers={
        "User-Agent": user_agent,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    opener = build_opener(ProxyHandler({"http": proxy, "https": proxy})) if proxy else None
    connection = opener.open(request, timeout=10) if opener else urlopen(request, timeout=10)
    with connection as response:
        soup = BeautifulSoup(response.read(), "html.parser")
        url = response.geturl()

    verses = []
    for container in soup.select('[data-lyrics-container="true"]'):
        for tag in container.select('[data-exclude-from-selection="true"], script, style'):
            tag.decompose()
        for br in container.find_all("br"):
            br.replace_with("\n")
        verse = container.get_text().strip()
        if verse:
            verses.append(verse)

    lyrics_text = "\n\n".join(verses)
    if not lyrics_text:
        raise ValueError(f"Could not find lyrics at {url}")

    return SongData(url=url, lyrics=lyrics_text)

df = df.sample(frac=1, random_state=42, ignore_index=True)

if __name__ == "__main__":
    reserved = {decade: 0 for decade in DECADES}
    fieldnames = ["song_id", "lyrics"]

    with open(DEST, "a", newline="") as f:
        writer = csv.writer(f)

        for _, song in df.iterrows():
            try:
                slug = generate_genius_slug(song["performer"], song["title"])
                lyrics = get_schema(slug, USER_AGENTS[0], None).lyrics
                writer.writerow([song["song_id"], lyrics])
                print(f'Scraped {song["title"]}')
            except Exception as e:
                print(f"Skipped: {e}")
