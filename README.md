# emoji_weather

🎉 A fun Python package for emoji-enhanced weather forecasts and mood-based sentence decoration.

## Installation

```bash
pip install git+https://github.com/zyjiang17/emoji_weather.git
```

## Usage

```python
from emoji_weather import emoji_weatherify_sentence, random_mood_forecast

print(emoji_weatherify_sentence("It's going to rain and be cloudy", temp_celsius=12, mood='gloomy'))
print(random_mood_forecast())
```
