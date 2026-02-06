import streamlit as st
from gtts import gTTS
import tempfile

st.title("🧠 Quiz App with True/False & Audio Feedback")

# Questions (mix of multiple choice and True/False)
questions = [
    {
        "question": "The Earth is flat.",
        "options": ["True", "False"],
        "answer": "False"
    },
    {
        "question": "Python is a programming language.",
        "options": ["True", "False"],
        "answer": "True"
    },
    {
        "question": "What is the capital of France?",
        "options": ["London", "Paris", "Berlin", "Madrid"],
        "answer": "Paris"
    }
]

# Quiz form
with st.form("quiz_form"):
    user_answers = []

    for i, q in enumerate(questions):
        st.subheader(f"Q{i+1}. {q['question']}")
        answer = st.radio(
            "Choose one:",
            q["options"],
            key=f"q{i}"
        )
        user_answers.append(answer)

    submitted = st.form_submit_button("Submit Quiz")

# Check answers
if submitted:
    score = 0
    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            score += 1

    st.success(f"🎉 Your score: {score} / {len(questions)}")

    if score == len(questions):
        st.balloons()

    # Generate speech using gTTS
    tts_text = f"Your score is {score} out of {len(questions)}."
    tts = gTTS(text=tts_text, lang='en')

    # Save to temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        tts.save(f.name)
        audio_path = f.name

    # Streamlit audio player
    st.audio(audio_path, format="audio/mp3")
