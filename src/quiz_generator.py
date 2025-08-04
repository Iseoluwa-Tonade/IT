import os
import json
from openai import OpenAI

def generate_quiz_for_topic(notes_filepath, level, topic):
    """
    Generates a multiple-choice quiz based on a file of notes.

    Args:
        notes_filepath (str): The path to the .md file containing the notes.
        level (str): The difficulty level of the topic.
        topic (str): The name of the topic.

    Returns:
        bool: True if quiz was generated successfully, False otherwise.
    """
    print(f"  > Generating quiz for topic: {topic}")

    # Read the content of the notes file
    try:
        with open(notes_filepath, 'r', encoding='utf-8') as f:
            notes_content = f.read()
    except FileNotFoundError:
        print(f"  > ERROR: Notes file not found at {notes_filepath}")
        return False
    except Exception as e:
        print(f"  > ERROR: Could not read notes file {notes_filepath}: {e}")
        return False

    # Check if notes content is substantial enough for a quiz
    if len(notes_content.split()) < 50: # Heuristic: need at least 50 words
        print("  > Notes content is too short to generate a meaningful quiz. Skipping.")
        return False

    # Use OpenAI to generate the quiz
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("  > WARNING: OPENAI_API_KEY not set. Skipping quiz generation.")
        return False

    client = OpenAI(api_key=api_key)

    system_prompt = "You are an expert educator and quiz creator. Your task is to create a multiple-choice quiz from the provided notes. The quiz should accurately test the knowledge contained in the notes."
    user_prompt = f"""
    Based on the following notes for a '{level}' learner on the topic of '{topic}', create a multiple-choice quiz with 5 questions.

    Return the quiz as a single, valid JSON object. Do not include any text or formatting outside of the JSON object.
    The JSON object must have a key named "questions", which is a list of 5 question objects.
    Each question object must have the following keys:
    - "question": A string containing the question text.
    - "options": A list of 4 unique strings representing the possible answers.
    - "answer": A string that is an exact match to one of the four options.

    --- NOTES ---
    {notes_content}
    --- END OF NOTES ---
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format={"type": "json_object"}, # Use JSON mode
            temperature=0.5,
        )
        quiz_json_str = response.choices[0].message.content
        quiz_data = json.loads(quiz_json_str)
    except json.JSONDecodeError as e:
        print(f"  > ERROR: Failed to decode JSON from OpenAI response: {e}")
        print(f"  > Received: {quiz_json_str}")
        return False
    except Exception as e:
        print(f"  > ERROR: OpenAI API call failed: {e}")
        return False

    # Save the quiz and answer key to files
    output_dir = os.path.dirname(notes_filepath)
    quiz_filepath = os.path.join(output_dir, f"{topic}_quiz.txt")
    answers_filepath = os.path.join(output_dir, f"{topic}_answers.txt")

    try:
        with open(quiz_filepath, 'w', encoding='utf-8') as qf, \
             open(answers_filepath, 'w', encoding='utf-8') as af:

            af.write(f"--- Answer Key for {topic} ---\n\n")

            for i, q in enumerate(quiz_data["questions"], 1):
                qf.write(f"{i}. {q['question']}\n")
                for opt in q['options']:
                    qf.write(f"   - {opt}\n")
                qf.write("\n")

                af.write(f"{i}. {q['answer']}\n")

        print(f"  > Quiz saved to {quiz_filepath}")
        print(f"  > Answers saved to {answers_filepath}")
        return True

    except (IOError, KeyError, TypeError) as e:
        print(f"  > ERROR: Failed to write quiz files: {e}")
        return False
