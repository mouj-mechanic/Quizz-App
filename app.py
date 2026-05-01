import json
from pathlib import Path
from typing import Any

from flask import Flask, redirect, render_template, request, session, url_for


def load_questions(filename: str | Path) -> list[dict[str, Any]]:
    """
    Load quiz questions from a JSON file.

    Returns:
        list of question dicts

    Raises:
        FileNotFoundError: if the file does not exist
        ValueError: if JSON is invalid or has the wrong structure
    """
    path = Path(filename)

    if not path.is_file():
        raise FileNotFoundError(f'Could not find "{path.name}". Make sure it exists next to app.py.')

    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f'"{path.name}" is not valid JSON. Check commas, quotes, and brackets.'
        ) from exc

    if not isinstance(data, list):
        raise ValueError(f'"{path.name}" should contain a JSON array (a list) of questions.')

    if len(data) == 0:
        return []

    return data


def calculate_percentage(score: int, total: int) -> float:
    """Return percentage from 0.0 to 100.0 (safe for total=0)."""
    if total == 0:
        return 0.0
    return (score / total) * 100.0


def get_final_message(percentage: float) -> str:
    """Return the final message based on the user's percentage."""
    if percentage >= 80:
        return "Excellent work!"
    if percentage >= 50:
        return "Good job, keep practicing!"
    return "Keep studying and try again!"


app = Flask(__name__)

# Needed for Flask sessions (store score + question index).
# For beginners: you can keep this for local use. If you deploy the app,
# change it to a long random value and keep it secret.
app.secret_key = "dev-secret-key-change-me"


def _get_questions_file() -> Path:
    return Path(__file__).resolve().parent / "questions.json"


def _load_questions_or_error():
    """
    Helper for routes:
    Returns (questions, error_message). If error_message is not None,
    do not continue with the quiz.
    """
    try:
        questions = load_questions(_get_questions_file())
    except (FileNotFoundError, ValueError) as exc:
        return None, str(exc)

    if not questions:
        return [], f'"{_get_questions_file().name}" is empty. Add at least 1 question to start the quiz.'

    return questions, None


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/start")
def start():
    session["current_index"] = 0
    session["score"] = 0
    return redirect(url_for("quiz"))


@app.get("/quiz")
def quiz():
    questions, error_message = _load_questions_or_error()
    if error_message:
        return render_template("result.html", error_message=error_message)

    current_index = int(session.get("current_index", 0))
    score = int(session.get("score", 0))

    total = len(questions)
    if current_index >= total:
        return redirect(url_for("result"))

    current = questions[current_index]
    question_text = current.get("question", "(missing question text)")
    options = current.get("options", {})

    return render_template(
        "quiz.html",
        question_number=current_index + 1,
        total_questions=total,
        question_text=question_text,
        options=options,
        score=score,
        error_message=None,
    )


@app.post("/answer")
def answer():
    questions, error_message = _load_questions_or_error()
    if error_message:
        return render_template("result.html", error_message=error_message)

    current_index = int(session.get("current_index", 0))
    score = int(session.get("score", 0))

    total = len(questions)
    if current_index >= total:
        return redirect(url_for("result"))

    selected = (request.form.get("choice") or "").strip().upper()
    if not selected:
        current = questions[current_index]
        return render_template(
            "quiz.html",
            question_number=current_index + 1,
            total_questions=total,
            question_text=current.get("question", "(missing question text)"),
            options=current.get("options", {}),
            score=score,
            error_message="Please select an answer before clicking Next.",
        )

    current = questions[current_index]
    correct = str(current.get("answer", "")).strip().upper()

    if selected == correct:
        score += 1

    session["score"] = score
    session["current_index"] = current_index + 1

    if session["current_index"] >= total:
        return redirect(url_for("result"))

    return redirect(url_for("quiz"))


@app.get("/result")
def result():
    questions, error_message = _load_questions_or_error()
    if error_message:
        return render_template("result.html", error_message=error_message)

    total = len(questions)
    score = int(session.get("score", 0))

    percentage = calculate_percentage(score, total)
    message = get_final_message(percentage)

    return render_template(
        "result.html",
        error_message=None,
        total_questions=total,
        score=score,
        percentage=percentage,
        message=message,
    )


if __name__ == "__main__":
    app.run(debug=True)

