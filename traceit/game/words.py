import random

nouns = ["cat", "dog", "bird", "fox"]
adjectives = ["happy", "sad", "angry", "joyful"]

def generate_phrase():
    """Генерирует случайное словосочетание из списка существительных и прилагательных."""
    noun = random.choice(nouns)
    adjective = random.choice(adjectives)
    return {"noun": noun,
            "adjective": adjective}