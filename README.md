# Flask Web Quiz App (Beginner Friendly)

This project is a **simple web quiz app** built with **Python + Flask**. It loads questions from `questions.json`, shows **one question at a time** in your browser, tracks your score using **Flask sessions**, and displays your **final score + percentage + message** at the end.

## Project structure

```
quiz_app/
├── app.py
├── main.py              # (optional) older terminal version
├── questions.json
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── quiz.html
│   └── result.html
│
└── static/
    └── style.css
```

## How to run the web app (Windows)

1. Open a terminal in the `quiz_app` folder.
2. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

3. Start the server:

```bash
py app.py
```

4. Open your browser:

`http://127.0.0.1:5000`

## How to add questions

Edit `questions.json`. It must be a JSON list (array) of objects like this:

```json
[
  {
    "question": "What is the capital of France?",
    "options": {
      "A": "Berlin",
      "B": "Madrid",
      "C": "Paris",
      "D": "Rome"
    },
    "answer": "C"
  }
]
```

Rules:
- Each question must have `"question"`, `"options"` (A/B/C/D), and `"answer"` (A/B/C/D).
- Make sure the JSON is valid (commas and quotes matter).

## How the Flask app works (step by step)

1. **`/` (home)**  
   Shows a welcome page with a **Start Quiz** button.

2. **`/start`**  
   Resets session values:
   - `session["current_index"] = 0`
   - `session["score"] = 0`  
   Then redirects to `/quiz`.

3. **`/quiz`**  
   Loads questions from `questions.json` and displays the current question based on:
   - `session["current_index"]`  
   The page shows radio buttons for the multiple-choice options.

4. **`/answer` (POST)**  
   Reads the selected option from the form, checks if it matches the `"answer"`, updates:
   - `session["score"]`
   - `session["current_index"]`  
   Then redirects to the next question or to `/result`.

5. **`/result`**  
   Calculates percentage with:
   - `calculate_percentage(score, total)`  
   Gets the final message with:
   - `get_final_message(percentage)`  
   Displays total questions, correct answers, percentage, and the message.

## Error handling included

The app shows a clear message if:
- `questions.json` is **missing**
- `questions.json` is **empty**
- `questions.json` has **invalid JSON**

## What this project teaches

- **Flask basics**: routes, templates, forms
- **Sessions**: storing `score` and `current_index`
- **JSON files**: loading questions from `questions.json`
- **Web app flow**: start → quiz → answer → result

