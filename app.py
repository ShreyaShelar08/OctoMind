from flask import Flask, render_template, request, jsonify
import random
import threading
import pyttsx3
from transformers import pipeline

app = Flask(__name__)

# Initialize TTS engine for optional system speech
engine = pyttsx3.init()

# Initialize HuggingFace emotion classifier
emotion_clf = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)

# Emotion map for emoji and UI color
EMOTION_MAP = {
    "joy": {"emoji": "😊", "color": "#FFD166", "mood": "Happy"},
    "love": {"emoji": "😍", "color": "#FF9AA2", "mood": "Loved"},
    "anger": {"emoji": "😡", "color": "#FF6B6B", "mood": "Angry"},
    "fear": {"emoji": "😨", "color": "#A0C4FF", "mood": "Fearful"},
    "surprise": {"emoji": "😲", "color": "#F6F6C9", "mood": "Surprised"},
    "sadness": {"emoji": "😢", "color": "#9BE7FF", "mood": "Sad"},
    "neutral": {"emoji": "😐", "color": "#BDB2FF", "mood": "Neutral"}
}

CANNED_REPLIES = {
    "sadness": "I’m sorry you feel that way. Take a deep breath — small steps help. Would you like a comforting quote?",
    "anger": "I understand. It might help to step back and breathe. Do you want a calming suggestion?",
    "fear": "It’s okay to feel scared. You are not alone. Want a grounding exercise?",
    "joy": "That’s wonderful! Keep it going — celebrate that moment!",
    "love": "Love feels great — hold onto that warmth!",
    "surprise": "Oh! That sounds surprising. Tell me more!",
    "neutral": "Thanks for sharing. Would you like to talk more?"
}

def speak_text(text):
    def worker(t):
        engine.say(t)
        engine.runAndWait()
    threading.Thread(target=worker, args=(text,), daemon=True).start()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    text = request.form.get('text', '')
    if not text.strip():
        return jsonify({"error": "No text provided"}), 400

    try:
        results = emotion_clf(text[:512])
    except Exception:
        results = [[{"label": "neutral", "score": 0.5}]]

    scores = results[0] if isinstance(results, list) else results
    top = max(scores, key=lambda x: x['score'])
    label = top['label'].lower()
    score = round(top['score'], 3)

    mapping = EMOTION_MAP.get(label, EMOTION_MAP["neutral"])
    emoji = mapping['emoji']
    color = mapping['color']
    mood = mapping['mood']

    follow_up = CANNED_REPLIES.get(label, "")

    # Optional system-level speech (not needed for browser)
    # speak_text(text)

    return jsonify({
        "emotion": mood,
        "emoji": emoji,
        "color": color,
        "advice": follow_up
    })


@app.route('/quote', methods=['GET'])
def get_quote():
    quotes = [
        "Even the darkest night will end and the sun will rise.",
        "You are enough, just as you are.",
        "Small steps every day lead to big changes.",
        "Breathe. You are stronger than you think.",
        "Storms make trees take deeper roots."
    ]
    quote = random.choice(quotes)
    return jsonify({"quote": quote})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
