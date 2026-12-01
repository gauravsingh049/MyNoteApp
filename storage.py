import json
import os

# Use Android's writable storage folder if available, otherwise current folder
DATA_DIR = os.getenv("FLET_APP_STORAGE_DATA", ".")
NOTES_FILE = os.path.join(DATA_DIR, "notes.json")
CATS_FILE = os.path.join(DATA_DIR, "categories.json")

DEFAULT_CATS = {
    "UI concepts": "#FD99FF",
    "Book Reviews": "#FF9E9E",
    "Anime & Manga": "#91F48F",
    "Personal Ideas": "#FFF599",
}

DEFAULT_NOTES = [
    {"title": "UI concepts worth existing", "body": "Minimalist dark mode with high-contrast pastel cards.", "category": "UI concepts"},
    {"title": "The Design of Everyday Things", "body": "Key takeaway: Good design makes affordances and signifiers obvious.", "category": "Book Reviews"},
    {"title": "Animes produced by Ufotable", "body": "Demon Slayer, Fate/stay night: Unlimited Blade Works, Fate/Zero.", "category": "Anime & Manga"},
    {"title": "Mangas planned to read", "body": "Vagabond, Berserk, Monster, 20th Century Boys.", "category": "Anime & Manga"},
]

def load_data():
    cats = DEFAULT_CATS.copy()
    if os.path.exists(CATS_FILE):
        with open(CATS_FILE, "r") as f:
            cats = json.load(f)

    notes = list(DEFAULT_NOTES)
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            notes = json.load(f)
    return cats, notes

def save_cats(cats):
    with open(CATS_FILE, "w") as f:
        json.dump(cats, f, indent=4)

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)

