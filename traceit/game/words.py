import random

nouns = ["cat", "dog", "bird", "fox"]
adjectives = ["happy", "sad", "angry", "joyful"]


def generate_phrase():
    noun = random.choice(nouns)
    adjective = random.choice(adjectives)
    return {"noun": noun, "adjective": adjective}
