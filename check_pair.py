# check_pair.py
from collections import Counter
from pathlib import Path
from typing import List, Tuple, Union, Optional, Set

Person = str
Pair = Tuple[Person, Person]


# ---------- parsing (same rules as your session files) ----------

def clean_name(name: str) -> str:
    return " ".join(name.strip().split())

def parse_training_blob(blob: str) -> List[Pair]:
    pairs: List[Pair] = []
    for line in blob.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if "&" not in line:
            raise ValueError(f"Invalid line (missing '&'): {line}")
        a, b = line.split("&", 1)
        pairs.append((clean_name(a), clean_name(b)))
    return pairs

def load_sessions_from_folder(folder: Union[str, Path], *, skip_files: Optional[Set[str]] = None) -> List[List[Pair]]:
    """
    Loads all session files in folder (your history files like 020126, 040925, ...)
    Skips non-files and hidden files. You can also skip specific filenames.
    """
    folder = Path(folder)
    skip_files = skip_files or set()
    sessions: List[List[Pair]] = []

    for p in sorted(folder.iterdir()):
        if not p.is_file():
            continue
        if p.name.startswith("."):
            continue
        if p.name in skip_files:
            continue

        text = p.read_text(encoding="utf-8")
        sessions.append(parse_training_blob(text))

    return sessions


# ---------- pair counting + query ----------

def norm_pair(a: Person, b: Person) -> Pair:
    return tuple(sorted((a, b)))

def build_pair_counts(history_sessions: List[List[Pair]]) -> Counter:
    counts = Counter()
    for session in history_sessions:
        for a, b in session:
            counts[norm_pair(a, b)] += 1
    return counts

def have_paired_before(name1: str, name2: str, pair_counts: Counter) -> int:
    """
    Returns how many times name1 & name2 have paired historically (0 if never).
    """
    a = clean_name(name1)
    b = clean_name(name2)
    if a == b:
        raise ValueError("Please input two different names.")
    return pair_counts.get(norm_pair(a, b), 0)


# ---------- CLI (run this file directly) ----------

def main():
    # If you also keep data/today.txt in the same folder, skip it so it isn't treated as a session.
    history = load_sessions_from_folder("ghost", skip_files={"today.txt"}) #Change ghost or trainings
    pair_counts = build_pair_counts(history)

    print(f"Loaded sessions: {len(history)}")
    print(f"Unique historical pairs: {len(pair_counts)}\n")

    while True:
        name1 = input("Name 1 (or 'q' to quit): ").strip()
        if name1.lower() in {"q", "quit", "exit"}:
            break
        name2 = input("Name 2: ").strip()

        try:
            n = have_paired_before(name1, name2, pair_counts)
            if n == 0:
                print(f"❌ Never paired before: {clean_name(name1)} - {clean_name(name2)}\n")
            else:
                print(f"✅ Paired before: {clean_name(name1)} - {clean_name(name2)} ({n} time(s))\n")
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
