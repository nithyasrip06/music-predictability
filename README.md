# Team Music: Predicting Song Success on the Billboard Hot 100

## Files
- features.py: functions for the six lyric features (lz_ratio, unique_ratio, etc.). Imported by fetch_lyrics.py and Prelim_Work.ipynb.
- fetch_lyrics.py: gets lyrics from Genius for the songs in sample.csv and saves lyric_features.csv. Needs a Genius API token (paste it into TOKEN).
- Prelim_Work.ipynb: cleans the Billboard data, builds the 1,000-song sample, gets Deezer previews, computes pitch entropy and saves songs_features.csv and year_features.csv.
- Q3.ipynb: models for Question 3 (linear regression, KNN and the baseline).

## Data
- hot100.csv: Billboard Hot 100 weekly charts
- sample.csv: the 1,000 sampled songs
- lyric_features.csv: output of fetch_lyrics.py
- audio_features.csv: Deezer matches and pitch entropy (saved by Prelim cell 2.11)
- Lyrics_Data_3301.csv: larger lyrics set from our team, used for Q3
- songs_features.csv, year_features.csv: final tables used in the models

## Run order
1. fetch_lyrics.py (makes lyric_features.csv)
2. Prelim_Work.ipynb (makes audio_features.csv, songs_features.csv and year_features.csv)
3. Q3.ipynb

Keep audio_features.csv in the folder. Without it, cell 2.11 downloads every preview again, which takes about an hour.

## Libraries
See requirements.txt.
