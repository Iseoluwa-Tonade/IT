import json
import os
import argparse
from content_generator import generate_notes_for_topic
from quiz_generator import generate_quiz_for_topic
from grader import grade_quiz

def load_curriculum(file_path):
    """Loads the curriculum from a JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Curriculum file not found at {file_path}")
        return None
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {file_path}")
        return None

def run_generation():
    """
    Orchestrates the course generation process (notes and quizzes).
    """
    print("Starting AI Course Generator...")
    script_dir = os.path.dirname(__file__)
    curriculum_path = os.path.join(script_dir, '..', 'curriculum', 'curriculum.json')

    curriculum_data = load_curriculum(curriculum_path)
    if not curriculum_data:
        return

    course_title = curriculum_data.get("course_title", "Untitled Course")
    print(f"Processing course: {course_title}")

    levels = curriculum_data.get("levels", {})
    for level, topics in levels.items():
        print(f"\nProcessing level: {level}")
        for topic, urls in topics.items():
            notes_filepath = generate_notes_for_topic(course_title, level, topic, urls)
            if notes_filepath:
                generate_quiz_for_topic(notes_filepath, level, topic)
    print("\nCourse generation process completed.")

def run_grading(user_answers_path):
    """
    Orchestrates the quiz grading process.
    """
    if not user_answers_path.endswith("_quiz.txt"):
        print("ERROR: The user answers file must be a quiz file, ending in '_quiz.txt'")
        print("This is needed to locate the corresponding answer key.")
        return

    # Infer the answer key path from the user answers path
    answer_key_path = user_answers_path.replace("_quiz.txt", "_answers.txt")

    grade_quiz(user_answers_path, answer_key_path)


def main():
    """
    Main function to parse command-line arguments and run the application.
    """
    parser = argparse.ArgumentParser(description="AI Course Generator: A tool to generate and grade courses.")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")

    # Sub-parser for the "generate" command
    parser_generate = subparsers.add_parser("generate", help="Generate course notes and quizzes from the curriculum.")

    # Sub-parser for the "grade" command
    parser_grade = subparsers.add_parser("grade", help="Grade a quiz.")
    parser_grade.add_argument(
        "user_answers_path",
        type=str,
        help="The file path to the user's completed quiz answers (e.g., 'courses/.../topic_quiz.txt')."
    )

    args = parser.parse_args()

    if args.command == "generate":
        run_generation()
    elif args.command == "grade":
        # To make it easier for the user, we assume they will provide the quiz file path.
        # We will then need to guide them to create an answer file based on that.
        # For now, we will just call the grader.
        # A better implementation would be to have the grader take user input interactively.
        print("NOTE: The grader expects a file with one answer per line.")
        print("The answers should correspond to the questions in the quiz file.\n")
        run_grading(args.user_answers_path)

if __name__ == "__main__":
    main()
