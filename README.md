# LaMusica

LaMusica is a Flask-based web application that retrieves song lyrics and classifies their emotional tone using a simple keyword-based analysis approach. Users can search by artist and song title or paste lyrics manually if automatic retrieval is unavailable.

## Project overview
The project addresses the problem of emotion-aware music discovery. Many music platforms organize songs by artist, genre, or popularity, but they do not always help users find tracks based on lyrical mood. LaMusica explores a lightweight and interpretable way to classify lyric emotion and present the results visually.

## Features
- Fetch lyrics from the Lyrics.ovh API.
- Paste lyrics manually when lyrics cannot be retrieved automatically.
- Analyse lyrics using keyword-based emotion scoring.
- Display emotion percentages in a bar chart.
- Handle missing lyrics, invalid input, and API errors gracefully.

## How it works
1. The user enters an artist and song title, or pastes lyrics directly.
2. The app retrieves lyrics from the Lyrics.ovh API when possible.
3. The lyrics are converted to lowercase and tokenised.
4. Each word is compared against predefined emotion keyword lists.
5. The dominant emotion is detected and shown to the user.
6. A bar chart displays the emotion distribution.

## Emotion categories
The current version of LaMusica uses five categories:
- Happy
- Sad
- Angry
- Fearful
- Hopeful

## Technologies used
- Python
- Flask
- HTML and Jinja2
- CSS
- JavaScript
- Chart.js
- Requests

## Project structure
- `app.py` — Flask application logic.
- `templates/` — HTML templates.
- `static/` — CSS and other static assets.
- `requirements.txt` — Python dependencies.
- `.gitignore` — Files and folders excluded from Git.

## Design choices
The system uses keyword-based analysis because it is transparent, lightweight, and easy to explain in an academic report. This makes it suitable for a prototype where interpretability matters more than model complexity. The manual input fallback also improves robustness when the external API cannot return lyrics.

## Evaluation
LaMusica demonstrates a functional end-to-end workflow, but its rule-based emotion detection should be treated as a transparent prototype rather than a production classifier. The bar chart improves interpretability, and the manual fallback makes the app more resilient to API failures. However, the keyword method cannot reliably capture context, sarcasm, metaphor, or mixed emotions.

## Limitations and future work
- Expand the emotion dictionary for better coverage.
- Add lemmatisation or stemming to improve matching.
- Replace the rule-based approach with a supervised NLP model.
- Support multi-label emotion prediction.
- Add a recommendation feature for similar songs.

## Testing
| Test case | Input | Expected result | Actual result |
|---|---|---|---|
| Successful lyric fetch | Artist and song title available on Lyrics.ovh | Lyrics returned and displayed | Lyrics fetched and shown |
| Missing lyrics on API | Song not available | Clear error message | Error shown to user |
| Manual lyric input | Lyrics pasted directly | Emotion analysis runs | Analysis works correctly |
| Clear emotion words | Words such as cry, alone, pain | High sadness score | Sadness dominates |
| Ambiguous lyrics | Mixed emotional terms | Mixed or uncertain result | Mixed output may appear |

## Installation
```bash
git clone https://github.com/alvarolangajr/LaMusica.git
cd LaMusica
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## References
- Lyrics.ovh provides a simple API for retrieving song lyrics [web:7].
- Chart.js documentation can be used for configuring the bar chart [web:8][web:10][web:13].
