import json
import os
import argparse
from content_generator import generate_notes_for_topic
from quiz_generator import generate_quiz_for_topic
from grader import run_interactive_quiz_session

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

def run_generation(curriculum_path):
    """
    Orchestrates the course generation process using a specific curriculum file.

    Args:
        curriculum_path (str): The path to the curriculum JSON file.
    """
    print("Starting AI Course Generator...")

    curriculum_data = load_curriculum(curriculum_path)
    if not curriculum_data:
        print(f"Failed to load curriculum from {curriculum_path}. Aborting.")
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

def main():
    """
    Main function to parse command-line arguments and run the application.
    """
    parser = argparse.ArgumentParser(description="AI Course Generator: A tool to generate and grade courses.")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")

    # --- Generate Command ---
    parser_generate = subparsers.add_parser("generate", help="Generate course notes and quizzes from a curriculum file.")
    parser_generate.add_argument(
        "-c", "--curriculum",
        type=str,
        default=os.path.join('curriculum', 'curriculum.json'),
        help="Path to the curriculum JSON file. Defaults to 'curriculum/curriculum.json'."
    )

    # --- Grade Command ---
    parser_grade = subparsers.add_parser("grade", help="Start an interactive quiz session.")
    parser_grade.add_argument(
        "quiz_filepath",
        type=str,
        help="The file path to the quiz you want to take (e.g., 'courses/.../topic_quiz.txt')."
    )

    args = parser.parse_args()

    if args.command == "generate":
        run_generation(args.curriculum)
    elif args.command == "grade":
        run_interactive_quiz_session(args.quiz_filepath)

if __name__ == "__main__":
    main()
