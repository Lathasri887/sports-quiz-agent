import json
import re


def parse_json_quiz(raw_text):
    data = json.loads(raw_text)
    questions = data.get("questions", [])

    parsed = []

    for q in questions:
        parsed.append({
            "question": q.get("question", ""),
            "options": q.get("options", {}),
            "correct_answer": q.get("correct_answer", ""),
            "explanation": q.get("explanation", "")
        })

    return parsed


def parse_text_quiz(raw_text):
    blocks = re.split(r"\n?-{3,}\n?", raw_text)

    parsed = []

    for block in blocks:
        if not block.strip():
            continue

        q = re.search(r"Question:\s*(.+)", block)
        options = dict(re.findall(r"([A-D])[).]\s*(.+)", block))
        ans = re.search(r"Correct Answer:\s*([A-D])", block)
        exp = re.search(r"Explanation:\s*(.+)", block, re.DOTALL)

        if q and options and ans:
            parsed.append({
                "question": q.group(1).strip(),
                "options": options,
                "correct_answer": ans.group(1).strip(),
                "explanation": exp.group(1).strip() if exp else ""
            })

    return parsed


def parse_quiz(raw_text):
    try:
        result = parse_json_quiz(raw_text)
        if result:
            return result
    except Exception:
        pass

    return parse_text_quiz(raw_text)