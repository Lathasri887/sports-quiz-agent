# 🏆 AI-Powered Sports Quiz Generator

## Project Overview

This project is an AI-powered Sports Quiz Generator built using Retrieval-Augmented Generation (RAG). It generates multiple-choice sports quizzes by combining historical sports knowledge stored in ChromaDB with recent information retrieved from web search, and uses Google's Gemini LLM to create accurate and engaging quiz questions.

---

## Features

- Select from multiple sports
- Choose quiz difficulty (Easy, Medium, Hard)
- Generates 4–5 MCQ questions
- Uses ChromaDB for historical sports facts
- Uses DuckDuckGo web search for recent sports updates
- AI-powered question generation using Gemini
- Interactive Streamlit interface
- Displays correct answers and explanations

---

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- ChromaDB
- DuckDuckGo Search
- JSON
- RAG (Retrieval-Augmented Generation)

---

## Project Structure

```
sports-quiz-agent/
│
├── chroma_db/
├── data/
│   └── sports_facts.json
├── src/
│   ├── config.py
│   ├── database.py
│   ├── generator.py
│   ├── parser.py
│   └── search.py
├── app.py
├── requirements.txt
├── README.md
└── .env.example
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/Lathasri887/sports-quiz-agent.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=models/gemini-3.5-flash
```

Run the application

```bash
streamlit run app.py
```

---

## Workflow

1. User selects Sport
2. User selects Difficulty
3. ChromaDB retrieves historical facts
4. DuckDuckGo retrieves latest sports news
5. Gemini generates quiz questions
6. Quiz is displayed in Streamlit
7. User receives score and explanations

---

## Future Improvements

- User leaderboard
- Timer-based quizzes
- More sports categories
- Question history
- Export quiz to PDF

---

## Author

**Pathlavath Lathasri**

B.Tech Computer Science Graduate
