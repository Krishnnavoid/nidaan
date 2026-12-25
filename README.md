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

Keep this file private. In Streamlit Community Cloud open the app settings, select Secrets, save the top-level setting above and reboot. Use a newly issued key. The tutor uses Sarvam v2 chat completions with sarvam-105b-conversations. For guided practice, AI requests send the generated question, current step, rule, language and, in Chapter coach, verified calculation and a local feedback category. Guided practice excludes raw answers. Textbook features share excerpts and questions as described below. A successful hint is cached per step and language. Requests can cost credits. Restrict access and set spending controls before enabling paid features. Review generated hints for accuracy.

## Ask the textbook

Select Ask the textbook. Search the built-in notes with “How does a map scale work?” or upload searchable PDFs and click Build textbook index. To check page references, try tests/sample.pdf and search “hypotenuse” for PDF page 2. The two-page sample is original test material. NCERT books are not bundled. Use the NCERT portal linked in the app for your edition.

Uploads replace the note search within this session. Upload all wanted volumes together. The app reads text on the Streamlit server, splits pages into overlapping 140-word passages and uses normalized TF-IDF vectors and FAISS cosine ranking. Search works best with English textbook terms. This is lexical retrieval, so paraphrases can miss. Physical PDF page indices can differ from printed pages. Scans, diagrams and formula layout may be lost. Check original pages. Clear books and results to remove the active index. Reloading can end the session.

Explain these sources sends the submitted question and up to three matched passages to Sarvam. In Chapter coach, the explanation button also includes any displayed textbook matches. AI responses and citations can be incorrect. No uploads are written to the project folder. Use only approved material without personal data and limit access to trusted users. Set resource limits and isolate PDF processing before a public rollout.

## Chapter coach

Start here. Try “hard map scales”, “easy part 2 chapter 3” or “medium algebra”. Choose Browse for the complete menu. English keyword search ranks local chapter cards. Ambiguous requests show choices. A chapter number alone can refer to either book. Unspecified difficulty defaults to Medium.

The chapter index follows [Ganita Prakash Parts 1 and 2 as listed by LearnCBSE](https://www.learncbse.in/ncert-solutions-for-class-8-maths/). Each chapter has one original problem family, 13 number variants and three nested levels. Easy asks for the first step, Medium adds a second and Hard adds a third. These samples cover selected skills in all chapters. They do not include the textbook or its complete exercise sets.

The local checker compares exact rational values and common wrong answers. After two misses, Show this step reveals the calculation. Sarvam can explain in English, Hindi or Hinglish. Its output never controls grading. Keyword retrieval runs locally without embeddings. Students can request practice by topic, but arbitrary pasted problems are unsupported. Progress is session-only.

## Practice lab

Start with a fractional equation or choose a skill in the sidebar and press Start this skill. Enter a number for each checkpoint. Two missed attempts unlock a worked step. Independent success advances through the six skills, cycling back after geometry. Errors or hints trigger a new example on the same skill. The sidebar shows completed rounds in this session. Refreshing can clear progress. The separate Learning overview uses synthetic data only.

This pilot checks numeric checkpoints, not handwritten work or alternate proofs. It uses a rule-based tutoring loop and optional AI hints. For a school rollout add authentication, consent, retention controls and teacher review. Run python -m unittest discover -s tests for offline checks.

## Analyst case study

Which skill deserves the next lesson? Across 12,960 synthetic attempts from 180 learners, two-step equations had 58.24% accuracy and averaged 47.1 seconds. Addition reached 82.29% in 29 seconds. Start with undoing addition before division and retest with unfamiliar equations. Timing and difficulty differences were built into the generator.

Guided learners gained 11.23 percentage points versus 4.10 for practice alone. The difference in changes was 7.13 points. Baselines differed and the simulation explicitly adds 7.5 points to guided success probabilities after week 4, subject to a cap. This demonstrates the calculation only. To estimate real impact, randomly assign comparable learners and assess both groups on the same new questions.

Each row records one response keyed by student, week, topic and item. Each learner has nine attempts per week for eight weeks. Seconds are simulated. Rule matches compare numeric answers with three predefined wrong operations. The dashboard compares weeks 1–4 with weeks 5–8 and filters by cohort and baseline proficiency.

Run python study.py to regenerate and overwrite the demo files with a fixed seed. Inspect analysis.sql for window functions, segmentation and cohort comparisons. In SQLite run SELECT * FROM comparison or SELECT * FROM difficulty against data/study.db.

## Portfolio wording

Built a Python, SQLite and Streamlit dashboard tracking seven learning metrics across 12,960 simulated algebra responses. Used SQL window functions to identify recurring errors and compared pre/post accuracy across two cohorts.
