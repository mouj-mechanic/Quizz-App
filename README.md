# Python Quiz App

A small **terminal quiz** that reads questions from a JSON file, asks you one at a time, checks your answers (A/B/C/D), and shows your score at the end.

## What this app does

- Loads quiz data from `questions.json`
- Shows a welcome message and each question with four options
- Validates your input until you enter A, B, C, or D (lowercase is OK)
- Gives feedback after every question
- At the end, shows how many you got right, your percentage, and a short message based on your score

## Project structure

```
quiz_app/
├── main.py           # Program logic: load JSON, loop, score, results
├── questions.json    # Quiz content (questions, options, correct letters)
└── README.md         # This file
```

## How to run the app

1. Install **Python 3** if you do not have it: https://www.python.org/downloads/

2. Open a terminal in the `quiz_app` folder.

3. Run:

   ```bash
   python main.py
   ```

   On some systems the command is `python3`:

   ```bash
   python3 main.py
   ```

## How to add new questions

Edit `questions.json` in a text editor. Keep valid JSON rules:

- The file is one **array** `[ ... ]` of objects.
- Each object has:
  - `"question"`: the question text (a string)
  - `"options"`: an object with keys `"A"`, `"B"`, `"C"`, `"D"` and string values
  - `"answer"`: the correct letter only, e.g. `"A"`, `"B"`, `"C"`, or `"D"`

Example:

```json
{
  "question": "What is 10 divided by 2?",
  "options": {
    "A": "3",
    "B": "5",
    "C": "6",
    "D": "20"
  },
  "answer": "B"
}
```

Add a comma after the previous question block if you add another object. The last item in the array must **not** have a trailing comma.

Tip: validate JSON using an online “JSON validator” if something breaks.

## What this project teaches

| Topic | Where it appears |
|--------|------------------|
| **Loading JSON** | `json.load()` in `load_questions()` |
| **Files and paths** | `Path`, `open()`, `encoding="utf-8"` |
| **Loops** | `for` over questions with `enumerate()` |
| **Input validation** | `get_user_choice()` `while` loop |
| **Functions** | Splitting the program into small, named pieces |
| **Error handling** | Missing file, bad JSON, empty quiz |
| **Math** | Percentage: `(correct / total) * 100` |

## Requirements

- Python 3 only — **no extra packages** (uses the standard library).
