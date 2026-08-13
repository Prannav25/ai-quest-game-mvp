# AI Quest Generator 🎮

A small AI-powered web app that turns a game concept into a structured video-game quest.

## What it does

1. Enter a game concept.
2. Choose a genre and difficulty.
3. Click **Generate Quest**.
4. The AI creates:
   - Quest title
   - Description
   - Objectives
   - Enemies / NPCs
   - Reward
   - Difficulty
   - Gameplay twist
5. Copy the generated quest as JSON.

## Tech stack

- Python
- Flask
- HTML/CSS/JavaScript
- OpenAI Responses API

The official OpenAI Python SDK uses `client.responses.create(...)` for the Responses API.

## Run locally

### 1. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Copy `.env.example` to `.env`:

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-5.5
```

Never commit `.env` to GitHub.

### 4. Start the app

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Demo mode

If no API key is configured, the app uses one built-in example quest. This makes it easy to demonstrate the UI before connecting the API.

## AI design

The backend sends the model a focused game-design instruction and requests JSON with a fixed set of fields. The frontend then renders those fields as a quest card.

## Future ideas

- Export directly to Unity
- Quest history
- NPC dialogue generation
- Multiple quest archetypes
- Save quests to a database
- Generate a complete quest chain

## Project goal

The goal was to build a small, useful AI product within a strict time limit rather than over-engineer it.
