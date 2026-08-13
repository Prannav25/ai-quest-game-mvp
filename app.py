import json
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

load_dotenv()

app = Flask(__name__)

DEMO_QUEST = {
    "title": "The Signal Beneath Neon",
    "description": "A rogue transmission from an abandoned megacorporation tower points to a hidden data core. Infiltrate the tower, recover the core, and escape before the security system locks down the district.",
    "objectives": [
        "Reach the abandoned tower without triggering the street cameras.",
        "Locate the underground server room.",
        "Recover the encrypted data core.",
        "Defeat or bypass the corporate security unit.",
        "Escape the tower before the lockdown completes."
    ],
    "enemies": [
        "Corporate security drones",
        "Rogue maintenance android",
        "Elite security officer"
    ],
    "reward": "1,200 credits + encrypted prototype weapon blueprint",
    "difficulty": "Medium",
    "gameplay_twist": "Every alarm level changes the route through the building, forcing the player to adapt instead of following one fixed path."
}


def generate_with_ai(concept, genre, difficulty):
    api_key = os.getenv("OPENAI_API_KEY")

    # Keep the project runnable even before an API key is added.
    if not api_key:
        return DEMO_QUEST, True

    client = OpenAI(api_key=api_key)

    instructions = """
You are a professional video-game quest designer.
Create concise, original, playable quests.
Return ONLY valid JSON with exactly these keys:
title, description, objectives, enemies, reward, difficulty, gameplay_twist.

Rules:
- objectives must contain 3 to 5 short strings
- enemies must contain 2 to 4 short strings
- difficulty must match the requested difficulty
- make the quest specific to the supplied concept and genre
- avoid copyrighted characters, franchises, or existing game quests
"""

    user_input = f"""
Game concept: {concept}
Genre: {genre}
Difficulty: {difficulty}
"""

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-5.5"),
        instructions=instructions,
        input=user_input,
        text={"format": {"type": "json_object"}},
    )

    data = json.loads(response.output_text)

    required = [
        "title", "description", "objectives", "enemies",
        "reward", "difficulty", "gameplay_twist"
    ]
    if not all(key in data for key in required):
        raise ValueError("AI returned an incomplete quest.")

    return data, False


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/generate")
def generate():
    body = request.get_json(silent=True) or {}

    concept = str(body.get("concept", "")).strip()
    genre = str(body.get("genre", "Fantasy")).strip()
    difficulty = str(body.get("difficulty", "Medium")).strip()

    if len(concept) < 10:
        return jsonify({"error": "Please enter a game concept with at least 10 characters."}), 400

    if len(concept) > 500:
        return jsonify({"error": "Keep the game concept under 500 characters."}), 400

    try:
        quest, demo_mode = generate_with_ai(concept, genre, difficulty)
        return jsonify({"quest": quest, "demo_mode": demo_mode})
    except Exception as exc:
        return jsonify({
            "error": "The AI request failed. Check your API key and try again.",
            "details": str(exc)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
