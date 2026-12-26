import streamlit as st
import os
questions=[
{
    "q":"What is the derivative of sin(x)?",
    "options": ["cos(x)","tan(x)", "-sin(X)"],
    "answer":"cos(x)"
},
{
    "q":"Which organelle is known as the powerhouse of the cell?",
    "options": ["Mitochondria","Ribosome","Nucleus","Golgi Body"],
    "answer":"Mitochondria"
},
{
    "q":"What is the SI unit of Force?",
    "options": ["Joule","Watt","Newton","Pascal"],
    "answer":"Newton"
},
]
score=0
for i,item in enumerate(questions):
    st.subheader(f"Q{i+1}):{item['q']}")
    choice=st.radio("Choose one:",item["options"], key=i)
    if choice==item["answer"]:
        score+=1
if st.button("Check Score!"):
    st.success(f"Your score is: {score} out of {len(questions)}")
elif score==len(questions):
    st.balloons()
else:
    st.info("Review the missed topics & try again")
    with(open("quiz_scores.txt","a")) as f:
        f.write(f"Score:{score}/{len(questions)}\n")
if os.path.exists("quiz_scores.txt"):
    with open("quiz_scores.txt","r") as f:
        st.text(f.read())