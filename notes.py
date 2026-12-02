import json
from pathlib import Path

# Notes  file path
NOTES_FILE = Path(__file__).parent / "notes.json"

def load_notes():
    """Load previously saved notes."""

    if  NOTES_FILE.exists():
        with open(NOTES_FILE, "r", encoding= "utf-8") as file:
            return json.load(file)

    return []

def save_note(note):
    """Save a new note."""

    notes = load_notes()
    notes.append(note)

    with open(NOTES_FILE, "w", encoding= "utf-8") as file:
        json.dump(notes, file, indent=4, ensure_ascii=False)

    return "Note saved successfully."

def get_notes():
    """Return all saved notes."""

    return load_notes()