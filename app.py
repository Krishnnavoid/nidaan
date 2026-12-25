import streamlit as st
import plotly.express as px
import pandas as pd
from study import read, classify, question, TOPICS
from sarvam_client import chat_completion, get_api_key

st.set_page_config(page_title="Nidaan · Class 8 Maths", layout="wide")
st.sidebar.title("Nidaan  /  निदान")
page = st.sidebar.radio(
    "Workspace",
    ["Chapter coach", "Practice lab", "Learning overview", "Ask the textbook"],
)
if page in ("Chapter coach", "Ask the textbook"):
    import voice_agent

    voice_agent.setup()
if page == "Ask the textbook":
    import library_rag

    library_rag.render()
    st.stop()
if page == "Chapter coach":
    import chapters

    chapters.render()
    st.stop()
if page == "Practice lab":
    from tutor import render

    render()
    st.stop()

st.title("Linear equations")
st.caption(
    "CLASS 8   /   SYNTHETIC DATA   /   8 WEEKS   •   Guided practice starts in week 5"
)
students = read("learners")
for col in ["cohort", "segment"]:
    choice = st.sidebar.selectbox(
        "Baseline segment" if col == "segment" else "Cohort",
        ["All"] + sorted(students[col].unique()),
    )
    if choice != "All":
        students = students[students[col] == choice]
df = read("scored").merge(students[["student"]], on="student")
if df.empty:
    st.warning("No learners in this selection.")
    st.stop()
st.sidebar.caption(f"{len(students)} learners  ·  {len(df):,} attempts")
st.sidebar.download_button(
    "Download attempts", df.to_csv(index=False), "synthetic_attempts.csv"
)
metrics = [
    ("Accuracy", f"{df.correct.mean():.1%}"),
    ("Mean time", f"{df.seconds.mean():.1f} s"),
    ("Pre/post change", f"{students.gain.mean():+.1f} pp"),
    ("Learners improved", f"{(students.gain>1e-6).mean():.1%}"),
    ("Rule matches", f"{df.matched.mean():.1%}"),
    ("Repeat matches", f"{df.repeated.sum()/max(1,df.matched.sum()):.1%}"),
    ("Two-step accuracy", f"{df[df.topic=='Two steps'].correct.mean():.1%}"),
]
for row in (metrics[:4], metrics[4:]):
    for box, (label, value) in zip(st.columns(len(row)), row):
        box.metric(label, value, border=True)
colors = ["#00796F", "#C55B22"]
left, right = st.columns([3, 2])
weekly = df.groupby(["week", "cohort"], as_index=False).correct.mean()
weekly.correct *= 100
fig = px.line(
    weekly,
    x="week",
    y="correct",
    color="cohort",
    markers=True,
    color_discrete_map=dict(zip(["Guided", "Practice"], colors)),
    labels={"correct": "Accuracy (%)", "week": "Week"},
)
fig.add_vline(x=4.5, line_dash="dot")
fig.update_yaxes(range=[0, 100])
fig.update_layout(
    legend=dict(orientation="h", title=""), height=340, margin=dict(t=10, b=10)
)
left.subheader("Weekly accuracy")
left.plotly_chart(fig, width="stretch")
rates = df.groupby("topic").correct.mean().sort_values()
right.subheader("Accuracy by skill")
for name, rate in rates.items():
    right.progress(float(rate), text=f"{name}   ·   {rate:.1%}")
right.info(
    f"Review {rates.index[0].lower()} first. Accuracy trails {rates.index[-1].lower()} by {(rates.iloc[-1]-rates.iloc[0])*100:.1f} percentage points."
)
st.subheader("Which errors recur?")
st.dataframe(
    df[df.correct == 0]
    .groupby("outcome")
    .agg(
        errors=("student", "size"),
        learners=("student", "nunique"),
        repeats=("repeated", "sum"),
    )
    .sort_values("errors", ascending=False),
    width="stretch",
)
st.caption(
    "Matches are possible explanations. Repeat counts exclude the first match per learner and skill. Other errors have no matching rule."
)
st.subheader("Before and after week 5")
summary = students.groupby("cohort").agg(
    learners=("student", "size"),
    before=("baseline", "mean"),
    after=("followup", "mean"),
    change_pp=("gain", "mean"),
)
st.dataframe(summary.round(2), width="stretch")
if len(summary) == 2:
    gap = summary.loc["Guided", "change_pp"] - summary.loc["Practice", "change_pp"]
    st.write(
        f"Guided minus practice change is {gap:+.2f} percentage points. The simulation includes a guided boost. Real learning impact remains unmeasured."
    )
with st.expander("Learner breakdown and definitions"):
    st.write(
        "Segments use weeks 1–4 accuracy. Support is below 50%, Developing is 50% to below 75%, Proficient is at least 75%. Improvement means higher accuracy in weeks 5–8. Rule matches use all attempts as denominator. Repeat matches use all rule matches."
    )
    st.dataframe(students.round(2), hide_index=True)
