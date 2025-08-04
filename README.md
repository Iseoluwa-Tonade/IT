# AI Course Generator

This is a command-line application that automates the creation of educational course materials. Using a simple curriculum file and the power of AI, it can generate notes and quizzes for various topics and skill levels.

## Features

-   **Automated Note Generation:** Fetches content from online sources and uses an AI model to synthesize it into clean, well-structured notes.
-   **Automatic Quiz Creation:** Generates multiple-choice quizzes based on the content of the notes.
-   **Skill Levels:** Supports different learning levels (e.g., beginner, intermediate, expert) based on the provided curriculum.
-   **Command-Line Interface:** Provides a simple and clear CLI for generating content and grading quizzes.
-   **Quiz Grading:** Includes a utility to grade user-submitted answers against an automatically generated answer key.

## Setup and Installation

1.  **Get the code:**
    Clone this repository to your local machine.

2.  **Install dependencies:**
    Navigate to the project directory and install the required Python libraries.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your API Key:**
    This application uses the OpenAI API to generate high-quality notes and quizzes. You must have an OpenAI API key for these features to work.

    Set your API key as an environment variable. This ensures your key remains secure.

    *   **macOS / Linux:**
        ```bash
        export OPENAI_API_KEY='your_api_key_here'
        ```
    *   **Windows (Command Prompt):**
        ```bash
        set OPENAI_API_KEY=your_api_key_here
        ```
    *   **Windows (PowerShell):**
        ```powershell
        $env:OPENAI_API_KEY="your_api_key_here"
        ```

    If the `OPENAI_API_KEY` is not set, the application will still run, but it will skip the AI-powered synthesis and quiz generation steps.

## Usage

The application is controlled via the `src/main.py` script and has two main commands: `generate` and `grade`.

### Generate Course Content

To generate all the notes and quizzes defined in your curriculum file, run the `generate` command:
```bash
python3 src/main.py generate
```
The generated files will be saved in the `courses/` directory, organized by course title, level, and topic.

### Grade a Quiz

To grade a quiz, you first need a file containing the user's answers, with one answer per line. Then, run the `grade` command and provide the path to the user's answer file.
```bash
python3 src/main.py grade 'path/to/your_answers.txt'
```
The grader expects the answer file path to correspond to a quiz file (e.g., `.../topic_quiz.txt`). It will automatically find the correct answer key (`.../topic_answers.txt`) to grade against.

**Example:**
If a quiz was generated at `courses/Introduction to Python/beginner/1_what_is_python_quiz.txt`, you would create a file with your answers (e.g., `my_answers.txt`) and run:
```bash
python3 src/main.py grade 'courses/Introduction to Python/beginner/1_what_is_python_quiz.txt'
```
*(Note: The current implementation requires the user to provide the path to the original quiz file, and it assumes a separate file with the user's answers exists. A future improvement would be an interactive grading session.)*

## Curriculum Format

The course structure is defined in a JSON file located in the `curriculum/` directory. You can create new `.json` files or edit the existing `curriculum.json`.

The structure is as follows:
```json
{
  "course_title": "Introduction to Python",
  "levels": {
    "beginner": {
      "1_what_is_python": ["https://www.python.org/doc/essays/blurb/"],
      "2_python_syntax": ["https://www.w3schools.com/python/python_syntax.asp"]
    },
    "intermediate": {
      "1_python_classes": ["https://docs.python.org/3/tutorial/classes.html"],
      "2_python_data_model": ["https://docs.python.org/3/reference/datamodel.html"]
    },
    "expert": {
      "1_advanced_metaclasses": ["URL_to_a_deep_dive_on_metaclasses"]
    }
  }
}
```
- **course_title**: The main title for the course. This will be used as the top-level folder name in `courses/`.
- **levels**: An object containing the different skill levels.
- **level name (e.g., "beginner")**: An object containing the topics for that level.
- **topic name (e.g., "1_what_is_python")**: The key is the topic name (prefix with numbers for ordering). The value is a list of one or more URLs to be used as source material for the notes.
