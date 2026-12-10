# Team Music: Predicting Song Success on the Billboard Hot 100

Each folder has one team member's code and the data it needs.
Run each notebook from inside its own folder. To run in Colab, upload all files from that person's folder first.

## nithyasri/ (data collection, pitch entropy, Question 3)

Code
- features.py: lyric feature functions, imported by fetch_lyrics.py and Prelim_work.ipynb
- fetch_lyrics.py: gets Genius lyrics for sample.csv and saves lyric_features.csv (paste a Genius token into TOKEN)
- Prelim_work.ipynb: cleans Billboard data, builds the sample, gets Deezer previews, computes pitch entropy, saves songs_features.csv and year_features.csv
- Q3.ipynb: Question 3 models (baseline, linear regression, KNN)

Data
- hot100.csv: Billboard Hot 100 weekly charts (from rwd-billboard-data on GitHub)
- lyrics.csv: larger lyrics set, used for Q3
- sample.csv: the 1,000 sampled songs
- lyric_features.csv: Genius lyric features (made by fetch_lyrics.py)
- audio_features.csv: Deezer matches and pitch entropy (made by Prelim cell 2.11)
- songs_features.csv: sample + lyric + audio features (used in Q3 Table Y)
- year_features.csv: larger lyrics set + lyric features (used in Q3 Table X)

Run order
1. fetch_lyrics.py
2. Prelim_work.ipynb
3. Q3.ipynb

Keep audio_features.csv in the folder. Without it, cell 2.11 downloads every preview again (about an hour).

## caroline/ (Question 2)
Code
- Preliminary_and_Question_2_Caroline_.ipynb contains the preparation and integration of the political and song datasets, preliminary exploratory data analysis, and the predictive analysis for Question 2.

Data
- refer to nithyasri's part for song datasets
- public-trust-in-government.zip: annual public trust measurements, containing public-trust-in-government.csv
- Party Government Since 1857 _ US House of Representatives_ History, Art & Archives.html: Historical political party control of the House, Senate, and presidency.                                                          

## alice/ (Questions 1 and 4)
[TODO Alice: files and run order]

## Libraries
See requirements.txt.
