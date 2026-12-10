# Team Music: Predicting Song Success on the Billboard Hot 100

Each folder has one team member's code and the data it needs.
Run each notebook from inside its own folder.

## nithyasri/ (data collection, pitch entropy, Question 3)
Files
- features.py: lyric feature functions, imported by fetch_lyrics.py and Prelim_Work.ipynb
- fetch_lyrics.py: gets Genius lyrics for sample.csv and saves lyric_features.csv (paste a Genius token into TOKEN)
- Prelim_Work.ipynb: cleans Billboard data, builds the sample, gets Deezer previews, computes pitch entropy, saves songs_features.csv and year_features.csv
- Q3.ipynb: Question 3 models (baseline, linear regression, KNN)

Run order
1. fetch_lyrics.py
2. Prelim_Work.ipynb
3. Q3.ipynb

Keep audio_features.csv in the folder. Without it, cell 2.11 downloads every preview again (about an hour).

## caroline/ (Question 2)
[TODO Caroline: files and run order]

## alice/ (Questions 1 and 4)
[TODO Alice: files and run order]

## Libraries
See requirements.txt.
