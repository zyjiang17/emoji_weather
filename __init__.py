"""
emoji_weather - A fun emoji-enhanced weather text package.
"""

def emoji_weatherify_sentence(sentence: str, temp_celsius: float = None, mood: str = None) -> str:
    """
    Takes a sentence and adds relevant emojis based on keywords, temperature, or mood.
    """
    keywords = {
        'rain': '🌧️',
        'sun': '☀️',
        'cloud': '☁️',
        'snow': '❄️',
        'storm': '⛈️',
        'wind': '🌬️',
        'hot': '🔥',
        'cold': '🧊',
    }

    moods = {
        'happy': '😊🌞',
        'gloomy': '😞🌧️',
        'angry': '😠🌩️',
        'chill': '😎☁️',
        'sad': '😢☔',
    }

    words = sentence.split()
    result = []
    for word in words:
        emoji = keywords.get(word.lower(), '')
        result.append(word + emoji)

    sentence_out = ' '.join(result)

    if temp_celsius is not None:
        if temp_celsius > 30:
            sentence_out += ' 🔥 (hot)'
        elif temp_celsius < 5:
            sentence_out += ' ❄️ (cold)'
        else:
            sentence_out += ' 🌤️ (moderate)'

    if mood and mood.lower() in moods:
        sentence_out += f" | Mood: {mood} {moods[mood.lower()]}"

    return sentence_out


def random_mood_forecast():
    """
    Returns a fake weather + mood forecast using emojis.
    """
    import random
    moods = ['happy', 'gloomy', 'chill', 'sad', 'angry']
    weather = ['☀️', '🌧️', '⛈️', '☁️', '❄️', '🌬️']
    mood = random.choice(moods)
    sky = random.choice(weather)
    return f"Today's vibe: {mood.upper()} {sky}"


def hello_biomni_emoji():
    print("🌈 This is the emoji_weather package. Definitely not a biology library.")
