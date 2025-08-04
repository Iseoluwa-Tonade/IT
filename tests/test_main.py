import pytest
import json
import os
import sys

# Add the src directory to the Python path so we can import the main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from main import load_curriculum

# Test case 1: Successful loading of a valid curriculum file
def test_load_curriculum_success(tmp_path):
    """
    Tests that load_curriculum correctly reads a valid JSON file.
    """
    # Create a dummy curriculum file in a temporary directory
    content = {"course_title": "Test Course", "levels": {"beginner": {}}}
    d = tmp_path / "curriculum"
    d.mkdir()
    p = d / "test.json"
    p.write_text(json.dumps(content))

    # Call the function with the path to the dummy file
    loaded_data = load_curriculum(str(p))

    # Assert that the loaded data matches the original content
    assert loaded_data == content

# Test case 2: File not found
def test_load_curriculum_file_not_found():
    """
    Tests that load_curriculum returns None when the file does not exist.
    """
    # Call the function with a non-existent file path
    loaded_data = load_curriculum("non_existent_file.json")

    # Assert that the function returns None
    assert loaded_data is None

# Test case 3: Invalid JSON content
def test_load_curriculum_invalid_json(tmp_path):
    """
    Tests that load_curriculum returns None when the file contains invalid JSON.
    """
    # Create a file with malformed JSON
    d = tmp_path / "curriculum"
    d.mkdir()
    p = d / "invalid.json"
    p.write_text('{"course_title": "Test Course", "levels":,}') # Malformed JSON

    # Call the function with the path to the invalid file
    loaded_data = load_curriculum(str(p))

    # Assert that the function returns None
    assert loaded_data is None

# Test case 4: Empty file
def test_load_curriculum_empty_file(tmp_path):
    """
    Tests that load_curriculum returns None for an empty file.
    """
    # Create an empty file
    d = tmp_path / "curriculum"
    d.mkdir()
    p = d / "empty.json"
    p.touch()

    # Call the function with the path to the empty file
    loaded_data = load_curriculum(str(p))

    # Assert that the function returns None
    assert loaded_data is None
