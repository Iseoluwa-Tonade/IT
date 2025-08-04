import os
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

def synthesize_notes_with_openai(raw_text, level, topic):
    """
    Uses the OpenAI API to synthesize raw text into structured notes.

    Args:
        raw_text (str): The raw text scraped from websites.
        level (str): The target learning level (e.g., 'beginner').
        topic (str): The topic of the notes.

    Returns:
        str: The synthesized notes, or the original raw text if an error occurs.
    """
    print("  > Synthesizing notes with OpenAI...")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("  > WARNING: OPENAI_API_KEY environment variable not found.")
        print("  > Skipping synthesis. Using raw extracted text.")
        return raw_text

    client = OpenAI(api_key=api_key)

    system_prompt = "You are an expert instructional designer. Your task is to create clear, concise, and well-structured educational notes from the provided raw text. The notes should be suitable for the specified learning level and topic. Use Markdown for formatting (e.g., headings, lists, bold text)."

    user_prompt = f"""
    Please generate notes for a '{level}' learner on the topic of '{topic}'.

    Here is the raw text scraped from one or more websites. It may be noisy and contain irrelevant information like navigation links, ads, or footers. Please clean it up and synthesize the core information into high-quality notes.

    --- RAW TEXT ---
    {raw_text}
    --- END OF RAW TEXT ---
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
        )
        synthesized_content = response.choices[0].message.content
        print("  > Synthesis complete.")
        return synthesized_content
    except Exception as e:
        print(f"  > Error during OpenAI API call: {e}")
        print("  > Using raw extracted text instead.")
        return raw_text


def generate_notes_for_topic(course_title, level, topic, urls):
    """
    Generates notes for a single topic by fetching, parsing, and synthesizing content.
    """
    print(f"Generating notes for: {course_title} - {level} - {topic}")

    try:
        output_dir = os.path.join('courses', course_title, level)
        os.makedirs(output_dir, exist_ok=True)
    except OSError as e:
        print(f"Error creating directory {output_dir}: {e}")
        return None

    all_content = ""
    headers = {'User-Agent': 'AI-Course-Generator/1.0'}

    for url in urls:
        print(f"  > Fetching content from {url}")
        try:
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')
            text = soup.get_text(separator='\n', strip=True)
            all_content += f"--- Content from {url} ---\n\n{text}\n\n"
        except requests.exceptions.RequestException as e:
            error_message = f"  > Error fetching {url}: {e}\n"
            print(error_message)
            all_content += error_message

    if not all_content.strip():
        print("  > No content fetched. Skipping note generation.")
        return None

    # Synthesize the collected content into notes
    notes = synthesize_notes_with_openai(all_content, level, topic)

    output_filepath = os.path.join(output_dir, f"{topic}.md")
    try:
        with open(output_filepath, 'w', encoding='utf-8') as f:
            f.write(notes)
        print(f"  > Notes saved to {output_filepath}")
        return output_filepath
    except IOError as e:
        print(f"Error writing to file {output_filepath}: {e}")
        return None
