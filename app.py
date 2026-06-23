import time
import re
import requests
from urllib.parse import quote
from flask import Flask, render_template, request

app = Flask(__name__)

EMOTION_KEYWORDS = {
    "happy": {"love", "joy", "smile", "good", "bright", "dance", "party", "fun", "sweet"},
    "sad": {"cry", "tears", "broken", "alone", "goodbye", "miss", "hurt", "pain", "healing"},
    "angry": {"hate", "mad", "fire", "rage", "fight", "blood", "scream"},
    "fearful": {"afraid", "fear", "dark", "nightmare", "scared", "shadow"},
    "hopeful": {"dream", "hope", "rise", "strong", "believe", "free", "future"},
}


def fetch_lyrics(artist: str, title: str):
    artist_encoded = quote(artist.strip(), safe="")
    title_encoded = quote(title.strip(), safe="")
    url = f"https://api.lyrics.ovh/v1/{artist_encoded}/{title_encoded}"

    for attempt in range(3):
        try:
            print("Fetching URL:", url)
            response = requests.get(url, timeout=(5, 12))
            response.raise_for_status()

            data = response.json()
            lyrics = data.get("lyrics", "").strip()

            if not lyrics:
                return {"ok": False, "error": "Lyrics were not returned by the API."}

            return {"ok": True, "lyrics": lyrics}

        except requests.exceptions.Timeout:
            if attempt < 2:
                time.sleep(1)
                continue
            return {"ok": False, "error": "Lyrics API timed out. Try again or paste lyrics manually."}

        except requests.exceptions.HTTPError:
            status_code = response.status_code
            print("Status:", status_code)
            print("Body:", response.text[:300])

            if status_code == 404:
                return {"ok": False, "error": "Lyrics not found for that artist and song."}
            if status_code == 502:
                return {
                    "ok": False,
                    "error": "Lyrics service is temporarily unavailable. Please try again in a moment or paste lyrics manually."
                }
            return {"ok": False, "error": f"Lyrics API error: {status_code}"}

        except requests.exceptions.RequestException as e:
            print("Network error:", str(e))
            return {"ok": False, "error": "Network error while fetching lyrics."}


def analyze_emotion(lyrics: str):
    text = lyrics.lower()
    words = re.findall(r"\b[a-z']+\b", text)

    scores = {emotion: 0 for emotion in EMOTION_KEYWORDS}

    for word in words:
        for emotion, keyword_set in EMOTION_KEYWORDS.items():
            if word in keyword_set:
                scores[emotion] += 1

    total_score = sum(scores.values())

    if total_score == 0:
        return {
            "emotion": "Neutral / Mixed",
            "scores": scores,
            "percentages": {emotion: 0 for emotion in scores},
            "explanation": "No strong emotion keywords were detected."
        }

    percentages = {
        emotion: round((score / total_score) * 100, 1)
        for emotion, score in scores.items()
    }

    max_score = max(scores.values())
    top_emotions = [emotion for emotion, score in scores.items() if score == max_score]

    if len(top_emotions) == 1:
        detected_emotion = top_emotions[0].capitalize()
        explanation = f"The lyrics are mostly {top_emotions[0]}, based on the emotion-word matches."
    else:
        detected_emotion = "Mixed: " + " / ".join(emotion.capitalize() for emotion in top_emotions)
        explanation = "The lyrics contain a tie between multiple top emotion categories."

    return {
        "emotion": detected_emotion,
        "scores": scores,
        "percentages": percentages,
        "explanation": explanation
    }


@app.route("/", methods=["GET", "POST"])
def home():
    artist = ""
    song = ""
    lyrics = ""
    result = ""
    chart_labels = []
    chart_values = []

    if request.method == "POST":
        print("FORM DATA:", request.form.to_dict())

        artist = request.form.get("artist", "").strip()
        song = request.form.get("song", "").strip()
        lyrics = request.form.get("lyrics", "").strip()

        action = request.form.get("action", "").strip()

        if not action:
            if "fetch_lyrics" in request.form:
                action = "fetch_lyrics"
            elif "analyze_emotion" in request.form:
                action = "analyze_emotion"

        if action == "fetch_lyrics":
            if not artist or not song:
                result = "Please enter both artist and song title."
            else:
                result_data = fetch_lyrics(artist, song)
                if result_data["ok"]:
                    lyrics = result_data["lyrics"]
                    result = "Lyrics fetched successfully."
                else:
                    result = result_data["error"]

        elif action == "analyze_emotion":
            if lyrics:
                analysis = analyze_emotion(lyrics)
                result = f"Detected emotion: {analysis['emotion']}"
                chart_labels = list(analysis["percentages"].keys())
                chart_values = list(analysis["percentages"].values())
            else:
                result = "Please enter lyrics first."

    return render_template(
        "index.html",
        artist=artist,
        song=song,
        lyrics=lyrics,
        result=result,
        chart_labels=chart_labels,
        chart_values=chart_values
    )


if __name__ == "__main__":
    app.run()