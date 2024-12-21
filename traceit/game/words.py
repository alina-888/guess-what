import random

nouns = ["toaster", "politician", "cactus", "bathtub",
         "waffle", "professor", "octopus", "briefcase",
         "flamingo", "saxophone", "grandma", "refrigerator",
         "umbrella", "pickle", "dentist", "spaceship", "potato",
         "penguin", "mustache", "toilet", "scarecrow", "hamburger",
         "mosquito", "microwave", "plumber", "kangaroo", "spaghetti",
         "volcano", "hippopotamus", "snowman", "banana", "librarian",
         "hamster", "chandelier", "windmill", "dolphin", "vacuum",
         "giraffe", "taco", "pillow", "escalator", "llama",
         "astronaut", "cheese", "unicycle", "washing machine",
         "pineapple", "caveman", "jellyfish", "accordion"]

adjectives = ["breakdancing", "grumpy", "philosophical", "ticklish",
              "dramatic", "confused", "moonwalking", "karaoke", "sneezing",
              "aristocratic", "rebellious", "seasick", "bodybuilding",
              "yodeling", "overdressed", "ninja", "operatic", "sunburned",
              "disco", "hangry", "paranoid", "medieval", "hyperactive",
              "sleepwalking", "vengeful", "dizzy", "rockstar", "clumsy",
              "undercover", "prehistoric", "sassy", "acrobatic", "gossiping",
              "bubblegum", "royal", "juggling", "tropical", "runway",
              "mindreading", "cowboy", "kung-fu", "rapping", "skydiving",
              "tango", "detective", "pirate", "zombie", "time-traveling", "superhero", "yoga"]


def generate_phrase():
    noun = random.choice(nouns)
    adjective = random.choice(adjectives)
    return {"noun": noun, "adjective": adjective}
