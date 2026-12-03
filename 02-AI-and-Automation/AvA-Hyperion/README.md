# AvA Hyperion (AI Voice Assistant)

A modular Python voice assistant capable of answering questions, generating AI images, fetching weather & news, getting directions, automating WhatsApp/Telegram messages, setting alarms, translating text, and looking up IMDb/Wikipedia info.

## Prerequisites

- **Python 3.9+**
- **Working Microphone & Speakers** (uses `pyttsx3` / SAPI5 on Windows and `SpeechRecognition`)

## Installation

Install the required Python packages:

```bash
pip install pyttsx3 SpeechRecognition pyaudio openai requests pyautogui pywhatkit wikipedia wolframalpha newsapi-python googletrans==4.0.0-rc1 cinemagoer
```

> **Windows `pyaudio` tip:** If `pip install pyaudio` fails on older Python versions, try `pip install pipwin && pipwin install pyaudio` or use Python 3.10–3.12.

## Required API Keys (Where to Put Them)

Before running `main_AvA.py`, add your API keys in the corresponding files:

| Feature | File | Variable / Placeholder | Where to Get Key |
| :--- | :--- | :--- | :--- |
| **AI Image Generation (DALL·E)** | `ImageGen.py` | `a = 'YOUR_OPENAI_API_KEY_HERE'` | [OpenAI Platform](https://platform.openai.com/api-keys) |
| **Google Maps Directions** | `Direction.py` | `api_key = 'YOUR_GOOGLE_MAPS_API_KEY'` | [Google Cloud Console](https://console.cloud.google.com/) (Directions API) |
| **Weather Reports** | `WEATHERI.py` | `api_key = "YOUR_OPENWEATHERMAP_API_KEY_HERE"` | [OpenWeatherMap](https://openweathermap.org/api) |
| **Latest News Headlines** | `main_AvA.py` | `api_key = 'YOUR_NEWS_API_KEY_HERE'` | [NewsAPI](https://newsapi.org/) |
| **WolframAlpha Q&A** | `main_AvA.py` | `app_id = 'YOUR_WOLFRAMALPHA_APP_ID_HERE'` | [WolframAlpha Developer Portal](https://developer.wolframalpha.com/) |

> **Note:** Features that don't use those keys (Wikipedia, YouTube/Google search via `pywhatkit`, jokes, alarms, reminders, IMDb) work without extra keys.

## How to Run

1. Open a terminal in `02-AI-and-Automation/AvA-Hyperion`.
2. Start the assistant:
   ```bash
   python main_AvA.py
   ```
3. Say **"arise"** to wake AvA and start issuing voice commands.
4. *(Optional)* Open `Webpage/index.html` in a browser to view the companion web dashboard and documentation.
