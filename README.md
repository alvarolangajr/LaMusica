# LaMusica

LaMusica is a Flask-based web application that retrieves song lyrics and classifies their emotional tone using a simple keyword-based analysis approach. Users can search by artist and song title or paste lyrics manually if automatic retrieval is unavailable.

## Features

- Fetch lyrics from the Lyrics.ovh API.
- Paste lyrics manually when lyrics cannot be retrieved automatically.
- Analyse lyrics using keyword-based emotion scoring.
- Display emotion percentages in a bar chart.
- Handle missing lyrics, invalid input, and API errors gracefully.

## How It Works

1. The user enters an artist and song title, or pastes lyrics directly.
2. The app retrieves lyrics from the Lyrics.ovh API when possible.
3. The lyrics are converted to lowercase and tokenised.
4. Each word is compared against predefined emotion keyword lists.
5. The dominant emotion is detected and shown to the user.
6. A bar chart displays the emotion distribution.

## Emotion Categories

The current version of LaMusica uses five categories:
- Happy
- Sad
- Angry
- Fearful
- Hopeful

## Technologies Used

- Python
- Flask
- HTML / Jinja2
- CSS
- JavaScript
- Chart.js
- Requests

## Project Structure

- `app.py` — Flask application logic.
- `templates/` — HTML templates.
- `static/` — CSS and other static assets.
- `requirements.txt` — Python dependencies.
- `.gitignore` — Files and folders excluded from Git.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/alvarolangajr/LaMusica.git
   cd LaMusica
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   python app.py
   ```

5. Open the app in your browser at:
   ```text
   http://127.0.0.1:5000
   ```

## Notes

- The app depends on the Lyrics.ovh API for automatic lyric retrieval.
- If lyrics are not available through the API, users can paste them manually.
- The emotion analysis is keyword-based, so it is best treated as a prototype rather than a production-ready classifier.

## License

Add a license here if needed.****
