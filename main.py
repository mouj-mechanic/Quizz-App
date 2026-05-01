"""
Simple terminal quiz application.
Loads questions from questions.json and scores the user's answers.
"""

import json
import os
import sys
from pathlib import Path

# Valid answer letters (used for input validation)
VALID_CHOICES = ("A", "B", "C", "D")


def clear_screen():
    """Clear the terminal for easier reading (Windows and Unix)."""
    # os.name is 'nt' on Windows, 'posix' on Linux/macOS
    command = "cls" if os.name == "nt" else "clear"
    os.system(command)


def load_questions(filename):
    """
    Load quiz questions from a JSON file.

    Returns a list of question dicts. Returns an empty list if:
    - the file is missing
    - the file is not valid JSON
    - the JSON is not a list (wrong structure)
    """
    path = Path(filename)

    # Check that the file exists before trying to open it
    if not path.is_file():
        print(f'Error: Could not find "{filename}".')
        print("Make sure the file exists in the same folder as main.py.")
        return []

    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print(f'Error: "{filename}" is not valid JSON.')
        print("Check for missing commas, quotes, or brackets.")
        return []

    # We expect a list of questions at the top level
    if not isinstance(data, list):
        print(f'Error: "{filename}" should contain a JSON array (list) of questions.')
        return []

    return data


def get_user_choice():
    """
    Ask the user for A, B, C, or D until the input is valid.
    Accepts lowercase and converts to uppercase.
    """
    while True:
        raw = input("Your answer (A/B/C/D): ").strip().upper()

        if raw in VALID_CHOICES:
            return raw

        print("Invalid choice. Please enter A, B, C, or D.")


def ask_question(question_data, question_number):
    """
    Show one question, get a valid answer, and return True if correct.

    question_data: dict with "question", "options", and "answer"
    question_number: 1-based index for display (Question 1, Question 2, ...)
    """
    # Pull out the parts we need (with safe defaults if keys are missing)
    text = question_data.get("question", "(missing question text)")
    options = question_data.get("options", {})
    correct_letter = str(question_data.get("answer", "")).strip().upper()

    print(f"\n--- Question {question_number} ---")
    print(text)
    print()

    # Show each option letter and its text
    for letter in VALID_CHOICES:
        label = options.get(letter, "(missing option)")
        print(f"  {letter}) {label}")

    user_choice = get_user_choice()

    # Compare the user's letter to the correct answer
    if user_choice == correct_letter:
        print("Correct!")
        return True

    # Show the text of the correct answer, not just the letter
    correct_text = options.get(correct_letter, correct_letter)
    print(f"Wrong! The correct answer was {correct_letter}) {correct_text}.")
    return False


def calculate_percentage(score, total):
    """
    Return the score as a percentage (0.0 to 100.0).
    If there are no questions, return 0.0 to avoid dividing by zero.
    """
    if total == 0:
        return 0.0
    return (score / total) * 100.0


def show_final_result(score, total):
    """
    Print summary: counts, percentage, and a message based on performance.
    """
    percentage = calculate_percentage(score, total)

    print()
    print("=" * 50)
    print("           QUIZ COMPLETE")
    print("=" * 50)
    print(f"Total questions:     {total}")
    print(f"Correct answers:     {score}")
    print(f"Score:               {percentage:.1f}%")
    print()

    # Final message depends on how well the user did
    if total == 0:
        print("No questions were loaded, so there is no score.")
    elif percentage >= 80:
        print("Excellent work!")
    elif percentage >= 50:
        print("Good job, keep practicing!")
    else:
        print("Keep studying and try again!")

    print()
    print("Thank you for playing the quiz. See you next time!")
    print("=" * 50)


def main():
    """Run the quiz: load questions, loop, score, show results."""
    # Path to questions.json next to this script (works from any working directory)
    script_dir = Path(__file__).resolve().parent
    questions_file = script_dir / "questions.json"

    clear_screen()

    print("=" * 50)
    print("       WELCOME TO THE PYTHON QUIZ")
    print("=" * 50)
    print()
    print("Answer each question by typing A, B, C, or D.")
    print("Press Enter after your choice.")
    print()

    questions = load_questions(questions_file)

    # Do not crash on empty file or empty list
    if not questions:
        print()
        print("No questions to display. Add questions to questions.json or fix errors above.")
        show_final_result(0, 0)
        sys.exit(0)

    score = 0
    total = len(questions)

    # Loop through each question: enumerate gives index (0,1,2...) and item
    for index, question_item in enumerate(questions, start=1):
        if ask_question(question_item, index):
            score += 1

    show_final_result(score, total)


if __name__ == "__main__":
    main()
