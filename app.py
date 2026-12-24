import streamlit as st
import plotly.express as px
import pandas as pd
from study import read, classify, question, TOPICS
from sarvam_client import chat_completion, get_api_key

st.set_page_config(page_title="Nidaan · Algebra", layout="wide")
st.sidebar.title("Nidaan  /  निदान")
page = st.sidebar.radio("Workspace", ["Learning overview","Practice lab"])
if page == "Practice lab":
    st.title("Check your reasoning")
    st.caption("Two questions per skill · Answers stay separate from the synthetic dataset.")
    topic = st.selectbox("Skill", TOPICS)
    questions = [(question(topic,x,a,b),x) for x,a,b in [(4,3,6),(7,2,8)]]
    answers = [st.number_input(q[0],value=None,step=1,key=q[0]) for q,x in questions]
    if None in answers:
        st.info("Enter both values of x to compare your reasoning.")
        st.stop()
    labels = [classify(topic,x,q[1],v) for (q,x),v in zip(questions,answers)]
    for ((eq,_),x),label in zip(questions,labels):
        st.write(f"{eq}  →  x = {x}  ·  {label}")
    if labels == ['Correct']*2:
        st.success("Both answers are correct.")
    elif labels[0]==labels[1] and labels[0]!='Other error':
        st.warning("Both answers match the same pattern. Check the inverse operation.")
    else:
        st.info("No consistent rule identified. Check each step by substitution.")
    st.write(["Subtract the constant from both sides.","Divide both sides by the coefficient of x.",
              "Subtract the constant first, then divide both sides by the coefficient of x."][TOPICS.index(topic)])
    lang = st.radio("Explanation language",["English","Hindi"],horizontal=True)
    if not get_api_key():
        st.caption("Optional Sarvam explanations require SARVAM_API_KEY in Streamlit Secrets.")
    elif st.button("Explain with Sarvam"):
        prompt = f"Explain these fixed examples in {lang} for Class 8 in under 90 words. Show steps and check answers. "
        prompt += str([(q[0],x,label) for (q,x),label in zip(questions,labels)])
        try:
            st.text(chat_completion([{"role":"user","content":prompt}]))
        except Exception:
            st.warning("Sarvam unavailable. Use the worked answers above and check your configuration.")
    st.stop()

st.title("Linear equations")
st.caption("CLASS 8   /   SYNTHETIC DATA   /   8 WEEKS   •   Guided practice starts in week 5")
students = read("learners")
for col in ["cohort","segment"]:
    choice = st.sidebar.selectbox("Baseline segment" if col=="segment" else "Cohort",["All"]+sorted(students[col].unique()))
    if choice!="All":
        students=students[students[col]==choice]
df = read("scored").merge(students[['student']],on='student')
if df.empty:
    st.warning("No learners in this selection.")
    st.stop()
st.sidebar.caption(f"{len(students)} learners  ·  {len(df):,} attempts")
st.sidebar.download_button("Download attempts",df.to_csv(index=False),"synthetic_attempts.csv")
metrics = [
 ("Accuracy",f"{df.correct.mean():.1%}"),("Mean time",f"{df.seconds.mean():.1f} s"),
 ("Pre/post change",f"{students.gain.mean():+.1f} pp"),("Learners improved",f"{(students.gain>1e-6).mean():.1%}"),
 ("Rule matches",f"{df.matched.mean():.1%}"),("Repeat matches",f"{df.repeated.sum()/max(1,df.matched.sum()):.1%}"),
 ("Two-step accuracy",f"{df[df.topic=='Two steps'].correct.mean():.1%}")]
for row in (metrics[:4],metrics[4:]):
    for box,(label,value) in zip(st.columns(len(row)),row):
        box.metric(label,value,border=True)
colors=['#00796F','#C55B22']
left,right=st.columns([3,2])
weekly=df.groupby(['week','cohort'],as_index=False).correct.mean()
weekly.correct*=100
fig=px.line(weekly,x='week',y='correct',color='cohort',markers=True,color_discrete_map=dict(zip(['Guided','Practice'],colors)),labels={'correct':'Accuracy (%)','week':'Week'})
fig.add_vline(x=4.5,line_dash='dot')
fig.update_yaxes(range=[0,100])
fig.update_layout(legend=dict(orientation='h',title=''),height=340,margin=dict(t=10,b=10))
left.subheader("Weekly accuracy")
left.plotly_chart(fig,width='stretch')
rates=df.groupby('topic').correct.mean().sort_values()
right.subheader("Accuracy by skill")
for name,rate in rates.items():
    right.progress(float(rate),text=f"{name}   ·   {rate:.1%}")
right.info(f"Review {rates.index[0].lower()} first. Accuracy trails {rates.index[-1].lower()} by {(rates.iloc[-1]-rates.iloc[0])*100:.1f} percentage points.")
st.subheader("Which errors recur?")
st.dataframe(df[df.correct==0].groupby('outcome').agg(errors=('student','size'),learners=('student','nunique'),repeats=('repeated','sum')).sort_values('errors',ascending=False),width='stretch')
st.caption("Matches are possible explanations. Repeat counts exclude the first match per learner and skill. Other errors have no matching rule.")
st.subheader("Before and after week 5")
summary=students.groupby('cohort').agg(learners=('student','size'),before=('baseline','mean'),after=('followup','mean'),change_pp=('gain','mean'))
st.dataframe(summary.round(2),width='stretch')
if len(summary)==2:
    gap=summary.loc['Guided','change_pp']-summary.loc['Practice','change_pp']
    st.write(f"Guided minus practice change is {gap:+.2f} percentage points. The simulation includes a guided boost. Real learning impact remains unmeasured.")
with st.expander("Learner breakdown and definitions"):
    st.write("Segments use weeks 1–4 accuracy. Support is below 50%, Developing is 50% to below 75%, Proficient is at least 75%. Improvement means higher accuracy in weeks 5–8. Rule matches use all attempts as denominator. Repeat matches use all rule matches.")
    st.dataframe(students.round(2),hide_index=True)
