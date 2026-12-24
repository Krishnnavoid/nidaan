import random
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
TOPICS = ["Addition", "Division", "Two steps"]
RULES = [
    "Added instead of subtracting",
    "Multiplied instead of dividing",
    "Skipped subtraction",
]


def question(topic, x, a, b):
    if topic == TOPICS[0]:
        return f"x + {b} = {x+b}", x + 2 * b
    if topic == TOPICS[1]:
        return f"{a}x = {a*x}", a * a * x
    return f"{a}x + {b} = {a*x+b}", x + b // a


def classify(topic, expected, trap, answer):
    if expected == answer:
        return "Correct"
    return RULES[TOPICS.index(topic)] if answer == trap else "Other error"


def generate():
    rng = random.Random(240566)
    rows = []
    for i in range(180):
        skill = rng.uniform(0.50, 0.99)
        for week in range(1, 9):
            for j, topic in enumerate(TOPICS):
                for item in range(3):
                    x, a = rng.randint(2, 15), rng.randint(2, 5)
                    equation, trap = question(topic, x, a, a * rng.randint(2, 5))
                    p = (
                        skill
                        - 0.12 * j
