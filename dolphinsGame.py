import random

dolphin_facts = [
    "Dolphins sleep with one half of their brain at a time. WOW",
    "Dolphins can recognize themselves in a mirror. HOT DAMN!",
    "A group of dolphins is called a pod.",
    "Dolphins communicate using whistles and body language.",
    "Some dolphins can swim up to 60 km/h.",
    "Dolphins have been observed using tools, like sponges, to protect their snouts.",
    "They have excellent eyesight both above and below the water.",
    "Dolphins give themselves unique names using signature whistles.",
    "They can stay underwater for up to 15 minutes.",
    "Dolphins are highly social and often help injured pod members."
]

# Generate between 1 and 5 random numbers
count = random.randint(1, 5)

for _ in range(count):
    num = random.randint(0, 100)
    fact = random.choice(dolphin_facts)
    print(f"Number: {num} — Dolphin Fact: {fact}")

