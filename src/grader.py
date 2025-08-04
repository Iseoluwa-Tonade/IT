import os
import re

def run_interactive_quiz_session(quiz_filepath):
    """
    Conducts an interactive quiz session with the user.

    Args:
        quiz_filepath (str): The path to the quiz file.
    """
    print(f"--- Starting Interactive Quiz ---")
    print(f"Loading quiz: {quiz_filepath}\n")

    # Infer the answer key path
    answer_key_path = quiz_filepath.replace("_quiz.txt", "_answers.txt")

    # Read the quiz questions and the answer key
    try:
        with open(quiz_filepath, 'r', encoding='utf-8') as f:
            quiz_lines = f.readlines()
    except FileNotFoundError:
        print(f"ERROR: Quiz file not found at '{quiz_filepath}'")
        return

    try:
        with open(answer_key_path, 'r', encoding='utf-8') as f:
            answer_key_lines = f.readlines()
    except FileNotFoundError:
        print(f"ERROR: Answer key file not found at '{answer_key_path}'")
        print("Please ensure it is in the same directory as the quiz file.")
        return

    # --- Parse the Answer Key ---
    correct_answers = []
    # Skip header in answer key if it exists
    if answer_key_lines and answer_key_lines[0].startswith("---"):
        answer_key_lines = answer_key_lines[2:]

    for line in answer_key_lines:
        line = line.strip()
        if not line:
            continue
        # Answer format is "1. The Answer". We extract "The Answer".
        match = re.match(r'\d+\.\s*(.*)', line)
        if match:
            correct_answers.append(match.group(1).strip())

    # --- Parse the Quiz File and Run the Session ---
    score = 0
    question_index = -1

    current_question_text = ""
    for line in quiz_lines:
        line = line.strip()
        if not line:
            continue

        # Check if the line is a question (e.g., "1. What is Python?")
        match = re.match(r'(\d+)\.\s*(.*)', line)
        if match:
            # If we were processing a previous question, ask it now
            if current_question_text:
                # This part is tricky because we don't have the options yet.
                # A better parsing approach is needed. Let's re-think.
                pass

    # Let's try a simpler parsing strategy.
    # We assume a block: Question, followed by options, then a blank line.

    questions = []
    current_question = None
    for line in quiz_lines:
        line = line.strip()
        if re.match(r'\d+\.\s*', line): # Starts with "1. ", "2. ", etc.
            if current_question:
                questions.append(current_question)
            current_question = {"question": line, "options": []}
        elif line.startswith('-') and current_question:
            current_question["options"].append(line)
    if current_question:
        questions.append(current_question)

    if not questions:
        print("ERROR: Could not parse any questions from the quiz file.")
        return

    if len(questions) != len(correct_answers):
        print("WARNING: The number of questions and answers don't match. Grading may be inaccurate.")

    for i, q_data in enumerate(questions):
        print(q_data["question"])
        for opt in q_data["options"]:
            print(f"  {opt}")

        user_answer = input("Your answer: ").strip()

        correct_answer = correct_answers[i] if i < len(correct_answers) else None

        if correct_answer and user_answer.lower() == correct_answer.lower():
            score += 1
            print("Correct!\n")
        elif correct_answer:
            print(f"Incorrect. The correct answer was: {correct_answer}\n")
        else:
            print("Could not find a correct answer for this question.\n")

    total_questions = len(correct_answers)
    if total_questions > 0:
        percentage = (score / total_questions) * 100
        print("\n--- Quiz Complete ---")
        print(f"Your final score is {score} out of {total_questions} ({percentage:.2f}%)")
    else:
        print("\n--- Quiz Complete ---")
        print("No questions were graded.")
