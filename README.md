# Nidaan | Class 8 learning analytics

Run from this folder with Python 3.12. The demo includes a SQLite database and CSV. No account is needed for analytics or rule-based practice.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Optional Sarvam tutoring

Revoke any exposed API key in your Sarvam dashboard. Create a fresh key and set SARVAM_API_KEY as a server environment variable or in the hosting service's Streamlit Secrets settings. For local Streamlit, put the following in .streamlit/secrets.toml and restart.

```toml
SARVAM_API_KEY = "replace-with-new-key"
```

Keep this file private. Practice lab sends only fixed problems, correct solutions, rule labels and language when you click Explain with Sarvam. Calls may cost credits. Restrict access before enabling paid calls on a public deployment. Review AI explanations for accuracy.

Try Addition with 16 and 23. Both answers match adding the constant instead of subtracting it. Try 4 and 7 for the correct pair. A repeated pattern is a hypothesis about reasoning. Ask the learner to explain the first step before drawing conclusions.

## Analyst case study

Which skill deserves the next lesson? Across 12,960 synthetic attempts from 180 learners, two-step equations had 58.24% accuracy and averaged 47.1 seconds. Addition reached 82.29% in 29 seconds. Start with undoing addition before division and retest with unfamiliar equations. Timing and difficulty differences were built into the generator.

Guided learners gained 11.23 percentage points versus 4.10 for practice alone. The difference in changes was 7.13 points. Baselines differed and the simulation explicitly adds 7.5 points to guided success probabilities after week 4, subject to a cap. This demonstrates the calculation only. To estimate real impact, randomly assign comparable learners and assess both groups on the same new questions.

Each row records one response keyed by student, week, topic and item. Each learner has nine attempts per week for eight weeks. Seconds are simulated. Rule matches compare numeric answers with three predefined wrong operations. The dashboard compares weeks 1–4 with weeks 5–8 and filters by cohort and baseline proficiency.

Run python study.py to regenerate and overwrite the demo files with a fixed seed. Inspect analysis.sql for window functions, segmentation and cohort comparisons. In SQLite run SELECT * FROM comparison or SELECT * FROM difficulty against data/study.db.

Run offline checks with python -m unittest discover -s tests -p test_study.py. The original Sarvam connectivity tests are separate.

## Portfolio wording

Built a Python, SQLite and Streamlit dashboard tracking seven learning metrics across 12,960 simulated algebra responses. Used SQL window functions to identify recurring errors and compared pre/post accuracy across two cohorts.
