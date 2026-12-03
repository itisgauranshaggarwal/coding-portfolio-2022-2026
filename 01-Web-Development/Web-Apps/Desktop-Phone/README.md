# Desktop-Phone (Web OS)

An iPhone-inspired web OS featuring built-in mini apps (Weather, Movie Search, AI Image Generator, Spotify Clone, Games, Calculator, Clock, and more).

## How to Run

1. Open `index.html` in your browser, **or** serve the folder with a local HTTP server (recommended so relative paths and fetch requests work cleanly):
   ```bash
   python -m http.server 8000
   ```
   Then visit `http://localhost:8000`.

## API Keys & Configuration

Several mini-apps inside `websites/` require your own API keys to fetch live data:

| App | File | Variable / Placeholder | Where to Get Key |
| :--- | :--- | :--- | :--- |
| **AI Image Generator** | `websites/aiimagegenerator/images/ai.html` | `OPENAI_API_KEY = "YOUR-API-KEY-HERE"` | [OpenAI Platform](https://platform.openai.com/api-keys) |
| **Weather App** | `websites/weather/weather.html` | `api_key = "YOUR_OPENWEATHERMAP_API_KEY_HERE"` | [OpenWeatherMap](https://openweathermap.org/api) |
| **Movie Search** | `websites/movie.html` | `YOUR_TMDB_API_KEY_HERE` (in `API_URL` and `SEARCH_API`) | [TMDB API](https://www.themoviedb.org/settings/api) |
| **Phone Dialer** | `websites/phone.html` | `tel:YOUR_PHONE_NUMBER_HERE` | Replace with a phone number if desired |

> **Note:** All other apps (Calculator, Digital Clock, Spotify Clone, Flappy Bird, etc.) work out of the box without any API keys.
