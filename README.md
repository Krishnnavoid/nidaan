# Nidaan (निदान) · Class 8 Maths Tutor

**[Try Nidaan — Live App](https://nidaan-ai-tutor.streamlit.app/)**

Nidaan helps students work through maths problems one step at a time. Students can type or speak, check an answer, and get a hint about a possible mistake. A separate analytics dashboard explores learning patterns using synthetic data.

**Try it without an API key.** Open **Chapter coach**, enter `hard question on percentages`, and select **Find practice**. If you calculate tax on the original price, the coach prompts you to check which price the tax applies to.

## Explore the app

| Workspace | What you can do |
| --- | --- |
| **Chapter coach** | Choose among 14 chapters from both parts of *Ganita Prakash*. Easy, Medium and Hard problems have one, two and three checkpoints respectively. |
| **Practice lab** | Try two related problems to see whether the same error recurs. Practise equations, fractions, fares, discounts and geometry. |
| **Ask the textbook** | Search original notes or upload searchable PDFs. Review matching passages and request a Sarvam explanation in English, Hindi or Hinglish. |
| **Learning overview** | Compare cohorts, filter by baseline proficiency, inspect repeated errors and download the selected attempts as CSV. |

## Run locally

Use Python 3.12. From a terminal, clone the repository and create a virtual environment.

```bash
git clone https://github.com/Krishnnavoid/nidaan.git
cd nidaan
python -m venv .venv
```

Activate it with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run these commands.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Local answer checks, study notes, PDF search and the analytics dashboard work without Sarvam.

## Enable voice and AI explanations

Create a key in the [Sarvam dashboard](https://dashboard.sarvam.ai/) with access to chat and speech. Set the environment variable `SARVAM_API_KEY` or create a local `.streamlit/secrets.toml` file with this entry.

```toml
SARVAM_API_KEY = "replace-with-your-own-key"
```

**Keep the key out of GitHub.** Restart Streamlit after changing secrets. Calls may incur charges. Restrict access and review spending controls before sharing a deployment.

1. Open **Chapter coach** or **Ask the textbook** and choose **Voice** in the sidebar.
2. Allow microphone access. Record up to 30 seconds in Hindi or English and select **Transcribe**.
3. Check the editable English transcript, especially signs and numbers. Use digits for numerical answers.
4. Submit the request or answer. Select **Listen** to generate audio and use the player to replay it. Switch to **Text** at any time.

Voice interaction is turn-based. Saaras v4 handles speech recognition and translation. Bulbul v4 Flash reads text aloud. Sarvam chat generates optional explanations. If speech is unavailable, check microphone permission, account access and credits.

## How the tutor works

**Practice.** The chapter coach matches keywords to original problem templates. Python checks exact numerical values, including fractions, and compares common wrong answers with known error patterns. A match suggests a possible misconception. After two misses, the learner can reveal the worked step. Guided attempts lead to another example at the same level. Independent success unlocks the next level where available.

**Textbook retrieval.** Select **Add searchable textbooks**, upload the desired chapters together and click **Build textbook index**. The app extracts page text with pypdf, splits it into overlapping passages, and ranks TF-IDF vectors with FAISS. Sarvam can use up to three retrieved passages to explain a question. Search works best with English terms found in the source.

**Scope.** The built-in notes cover selected skills across 14 chapters. Official books are available separately through the [NCERT textbook portal](https://ncert.nic.in/textbook.php). Scans, diagrams and formula layouts may be missed. PDF page numbers can differ from printed ones. Check AI explanations and citations against the source.

## Learning analytics

The demo contains **12,960 simulated attempts** from **180 learners** across eight weeks. SQLite views calculate repeated rule matches, baseline proficiency and changes in accuracy. Pandas and Plotly power the Streamlit dashboard.

| Simulated cohort | Weeks 1–4 | Weeks 5–8 | Mean change |
| --- | ---: | ---: | ---: |
| Guided | 64.94% | 76.17% | +11.23 percentage points |
| Practice | 68.61% | 72.72% | +4.10 percentage points |

The generator adds a performance boost to the guided cohort. These results demonstrate the analysis and cannot establish real tutoring effectiveness. Live practice answers stay separate from the demo.

Inspect [analysis.sql](analysis.sql) for the calculations. Running `python study.py` regenerates and overwrites the demo CSV and SQLite database using a fixed seed.

## Deployment and privacy

On [Streamlit Community Cloud](https://share.streamlit.io/), select `Krishnnavoid/nidaan`, branch `main`, entry point `app.py` and Python 3.12. Add the key under **Advanced settings → Secrets** if you want AI features.

- Uploaded books are processed on the Streamlit server. The index and practice progress are session-based and can disappear on refresh.
- **Transcribe** sends the recording to Sarvam. **Listen** sends the selected text. AI explanations may send questions, feedback and relevant source passages.
- Avoid personal information in recordings, questions and uploads. Use only materials you have permission to process. Review consent and data handling before classroom use.

## Development

| File | Responsibility |
| --- | --- |
| `app.py` | Navigation and analytics dashboard |
| `chapters.py`, `tutor.py` | Practice generation, answer checks and feedback |
| `library_rag.py` | PDF extraction, retrieval and source references |
| `voice_agent.py`, `sarvam_client.py` | Speech and chat integrations |
| `study.py`, `analysis.sql` | Synthetic dataset and analytics queries |

Run the offline test suite from the repository root.

```bash
python -m unittest discover -s tests
```

Test microphone recording, playback and live API access separately on the target device.
