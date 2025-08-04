import os

def grade_quiz(user_answers_path, answer_key_path):
    """
    Grades a user's quiz answers against an answer key.

    Args:
        user_answers_path (str): The path to the file with the user's answers.
        answer_key_path (str): The path to the file with the correct answers.
    """
    print(f"--- Grading Quiz ---")
    print(f"User Answers: {user_answers_path}")
    print(f"Answer Key: {answer_key_path}")

    try:
        with open(user_answers_path, 'r', encoding='utf-8') as f:
            user_answers = f.readlines()
    except FileNotFoundError:
        print(f"\nERROR: User answers file not found at '{user_answers_path}'")
        return

    try:
        with open(answer_key_path, 'r', encoding='utf-8') as f:
            correct_answers = f.readlines()
    except FileNotFoundError:
        print(f"\nERROR: Answer key file not found at '{answer_key_path}'")
        return

    # Basic validation
    if not user_answers or not correct_answers:
        print("\nERROR: One or both files are empty. Cannot grade.")
        return

    # Skip header in answer key if it exists
    if correct_answers[0].startswith("---"):
        correct_answers = correct_answers[2:] # Skip header and blank line

    score = 0
    total_questions = len(correct_answers)

    print("\n--- Results ---")
    for i in range(total_questions):
        # Clean up both answers for comparison
        user_answer = user_answers[i].strip() if i < len(user_answers) else ""
        correct_answer = correct_answers[i].strip()

        # The correct answer is in the format "1. The Answer". We want "The Answer".
        correct_answer_text = '. '.join(correct_answer.split('. ')[1:])

        # The user's answer might be just "The Answer" or "1. The Answer"
        user_answer_text = '. '.join(user_answer.split('. ')[1:]) if '.' in user_answer else user_answer

        is_correct = user_answer_text.lower() == correct_answer_text.lower()

        if is_correct:
            score += 1
            print(f"Question {i+1}: Correct! :)")
        else:
            print(f"Question {i+1}: Incorrect. :(")
            print(f"  > Your answer:    '{user_answer_text}'")
            print(f"  > Correct answer: '{correct_answer_text}'")

    if total_questions > 0:
        percentage = (score / total_questions) * 100
        print("\n--- Final Score ---")
        print(f"{score} out of {total_questions} correct ({percentage:.2f}%)")
    else:
        print("\nNo questions found in the answer key to grade.")
