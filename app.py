import streamlit as st

from src.config import SUPPORTED_SPORTS, DIFFICULTY_LEVELS
from src.database import setup_and_populate_db
from src.generator import compile_quiz_data

# -----------------------------
# Initialize ChromaDB
# -----------------------------
@st.cache_resource
def initialize():
    setup_and_populate_db()

initialize()

# -----------------------------
# Streamlit Page
# -----------------------------
st.set_page_config(
    page_title="Sports Quiz Generator",
    page_icon="🏆",
)

st.title("🏆 AI-Powered Sports Quiz Generator")

st.write(
    "Generate sports quizzes using ChromaDB + Web Search + Gemini."
)

# -----------------------------
# Sidebar
# -----------------------------
sport = st.sidebar.selectbox(
    "Select Sport",
    SUPPORTED_SPORTS,
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    DIFFICULTY_LEVELS,
)

# -----------------------------
# Generate Button
# -----------------------------
if st.button("Generate Quiz"):

    with st.spinner("Generating Quiz..."):

        try:

            questions, context, raw = compile_quiz_data(
                sport,
                difficulty,
            )

            st.success("Quiz Generated!")

            for i, q in enumerate(questions, start=1):

                st.subheader(f"Question {i}")

                st.write(q["question"])

                for key, value in q["options"].items():
                    st.write(f"**{key}.** {value}")

                st.success(
                    f"Correct Answer: {q['correct_answer']}"
                )

                st.info(
                    q["explanation"]
                )

                st.divider()

            with st.expander("Retrieved Context"):
                st.write(context)

        except Exception as e:
            st.error(e)