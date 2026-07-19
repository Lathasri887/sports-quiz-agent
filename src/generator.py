"""
The RAG brain.
Retrieves historical facts from ChromaDB and recent news from DuckDuckGo,
then asks Gemini to generate a sports quiz.
"""

from google import genai

from src.config import GEMINI_API_KEY, GEMINI_MODEL
from src.database import query_historic_facts
from src.search import get_live_news_context
from src.parser import parse_quiz

NUM_QUESTIONS = 4


def build_context(sport):
    db_query = f"{sport} history championships rules records"

    facts = query_historic_facts(
        sport=sport,
        query_text=db_query,
        n_results=3,
    )

    if facts:
        history = "\n".join(f"- {fact}" for fact in facts)
    else:
        history = "No historical facts available."

    news = get_live_news_context(sport)

    return f"""
Historical Facts:
{history}

Latest News:
{news}
"""


def compile_quiz_data(sport, difficulty):
    client = genai.Client(api_key=GEMINI_API_KEY)

    context = build_context(sport)

    prompt = f"""
You are an expert sports quiz generator.

Use ONLY the information below.

Sport: {sport}
Difficulty: {difficulty}

{context}

Generate exactly {NUM_QUESTIONS} multiple-choice questions.

Return ONLY valid JSON.

Example:

{{
  "questions": [
    {{
      "question": "Who won the FIFA World Cup in 2022?",
      "options": {{
        "A": "France",
        "B": "Argentina",
        "C": "Brazil",
        "D": "Germany"
      }},
      "correct_answer": "B",
      "explanation": "Argentina defeated France in the final."
    }}
  ]
}}

Do not include markdown.
Do not include ```json.
Return only JSON.
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    raw_text = response.text.strip()

    print("\n========== GEMINI RESPONSE ==========")
    print(raw_text)
    print("=====================================\n")

    questions = parse_quiz(raw_text)

    if not questions:
        raise Exception("Unable to parse Gemini response.")

    return questions, context, raw_text