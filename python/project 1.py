import streamlit as st
import random
import base64

# Set background image
def set_bg(image_file):
    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    page_bg = f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        animation: moveBg 20s infinite alternate;
    }}

    @keyframes moveBg {{
        0% {{background-position: left;}}
        50% {{background-position: center;}}
        100% {{background-position: right;}}
    }}
    </style>
    """
    st.markdown(page_bg, unsafe_allow_html=True)

# Apply background
set_bg("background.jpeg")

# Title
st.title("🤖 AI Placement Interview Simulator")
st.write("Welcome! Practice your interview skills here.")

# Interview Questions
questions = [
    "Tell me about yourself.",
    "Why do you want this job?",
    "What are your strengths?",
    "What are your weaknesses?",
    "Why should we hire you?",
    "How do you handle stress?",
    "Describe a challenge you solved.",
    "What motivates you?"
]

# Store question in session
if 'question' not in st.session_state:
    st.session_state['question'] = random.choice(questions)

# Display Question
st.subheader("Interview Question")
st.write(st.session_state['question'])

# Tips
st.markdown("### Tips for Answering")
st.write("- Speak confidently")
st.write("- Highlight relevant skills")
st.write("- Use real examples")

# Input
answer = st.text_input("Type your answer here:")

# Submit button
if st.button("Submit Answer"):
    if len(answer.strip()) > 30:
        st.success("Excellent, detailed answer! Keep it up.")
        st.balloons()
    elif len(answer.strip()) > 12:
        st.info("Good answer. Try to elaborate more with examples.")
    elif len(answer.strip()) > 0:
        st.warning("Please provide a more complete answer.")
    else:
        st.error("Please enter your answer before submitting.")

# Next Question
if st.button("Next Question"):
    st.session_state['question'] = random.choice(questions)
    st.rerun()