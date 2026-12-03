# Jarvis Assistant

An earlier multi-version personal AI assistant built in Python, evolving across three iterations:

- **`TTT version/`** — Text-to-Text assistant (`jarvisTTT.py`)
- **`STS version/`** — Speech-to-Speech voice assistant (`Jarvis_Main.py`) with GUI & Spotify clone integration
- **`New version/`** — Updated voice assistant (`Jarvis_main.py`) with expanded automation modules

## Installation

Install the required Python packages (also listed in `STS version/MODULES.txt`):

```bash
pip install pyttsx3 SpeechRecognition pyaudio requests beautifulsoup4 pyautogui plyer pywhatkit wikipedia pillow pygame pynput
```

## Configuration

Before running `New version` or `STS version`:

1. **Assistant Password:** Open `password.txt` in the version folder you want to run and replace `YOUR_JARVIS_PASSWORD_HERE` with your chosen password.
2. **WhatsApp Automation (Optional):** In `Whatsapp.py`, replace `YOUR_CONTACT_1_NUMBER` .. `YOUR_CONTACT_4_NUMBER` (and `+91_YOUR_CONTACT_*_NUMBER`) with actual phone numbers/contact names.
3. **YouTube Stats Widget (Optional):** In `YTAPI.html`, replace `YOUR_YOUTUBE_DATA_API_KEY_HERE` with a [YouTube Data API v3](https://console.cloud.google.com/) key.

## How to Run

- **Text version (`TTT version`):**
  ```bash
  cd "TTT version"
  python jarvisTTT.py
  ```
- **Voice versions (`STS version` or `New version`):**
  ```bash
  cd "New version"
  python Jarvis_main.py
  ```
  *(Or `cd "STS version" && python Jarvis_Main.py`.)*
