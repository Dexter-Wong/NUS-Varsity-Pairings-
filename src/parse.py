from pathlib import Path
from typing import List, Tuple, Union

Person = str

def clean_name(name: str) -> str:
    return " ".join(name.strip().split())

def parse_training_blob(blob: str) -> List[Tuple[Person, Person]]:
    pairs = []
    for line in blob.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if "&" not in line:
            raise ValueError(f"Invalid line (missing '&'): {line}")
        a, b = line.split("&", 1)
        pairs.append((clean_name(a), clean_name(b)))
    return pairs

def load_sessions_from_folder(folder: Union[str, Path]) -> List[List[Tuple[Person, Person]]]:
    """
    Loads ALL files in `folder` (regardless of extension), sorted by filename.
    Skips directories and hidden files.
    """
    folder = Path(folder)
    sessions: List[List[Tuple[Person, Person]]] = []

    for p in sorted(folder.iterdir()):
        if not p.is_file():
            continue
        if p.name.startswith("."):
            continue

        text = p.read_text(encoding="utf-8")
        sessions.append(parse_training_blob(text))

    return sessions
