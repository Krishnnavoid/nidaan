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
                        + 0.012 * week
                        + (0.075 if week > 4 and i % 2 else 0)
                    )
                    answer = (
                        x
                        if rng.random() < min(0.98, p)
                        else (trap if rng.random() < 0.68 else x - 1)
                    )
                    rows.append(
                        (
                            f"S{i+1:03}",
                            "Guided" if i % 2 else "Practice",
                            week,
                            topic,
                            item + 1,
                            equation,
                            x,
                            answer,
                            classify(topic, x, trap, answer),
                            rng.randint(12, 46) + 9 * j,
                        )
                    )
    frame = pd.DataFrame(
        rows,
        columns="student cohort week topic item equation expected answer outcome seconds".split(),
    )
    frame.to_csv(ROOT / "data/synthetic.csv", index=False)
    with sqlite3.connect(ROOT / "data/study.db") as db:
        frame.to_sql("attempts", db, index=False, if_exists="replace")
        db.executescript((ROOT / "analysis.sql").read_text())


def read(view):
    with sqlite3.connect(f"file:{ROOT}/data/study.db?mode=ro", uri=True) as db:
        return pd.read_sql_query("SELECT * FROM " + view, db)


if __name__ == "__main__":
    generate()
    print(read("comparison"))
    print(read("difficulty"))
