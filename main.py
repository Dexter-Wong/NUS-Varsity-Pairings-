# main.py
from collections import Counter, defaultdict
from itertools import combinations
from src.parse import load_sessions_from_folder
from pathlib import Path
from typing import Tuple, List, Dict, Union


def norm_pair(a: str, b: str) -> Tuple[str, str]:
    """Order-independent pair key."""
    return tuple(sorted((a, b)))

def load_attendees(path: Union[str, Path]) -> List[str]:
    """
    Loads today's attendees from a file (one name per line).
    Normalizes spacing and removes duplicates while preserving order.
    """
    path = Path(path)
    seen = set()
    attendees = []

    for line in path.read_text(encoding="utf-8").splitlines():
        name = " ".join(line.strip().split())
        if not name:
            continue
        if name not in seen:
            seen.add(name)
            attendees.append(name)

    return attendees


def build_pair_counts(history_sessions: List[List[Tuple[str, str]]]) -> Counter:
    """Count how many times each pair happened across all history sessions."""
    counts = Counter()
    for session in history_sessions:
        for a, b in session:
            counts[norm_pair(a, b)] += 1
    return counts


def bucket_pairs_by_frequency(attendees: List[str], pair_counts: Counter) -> Dict[int, List[Tuple[str, str]]]:
    """
    Buckets all possible pairs among attendees by historical frequency.
    {0: [(A,B), ...], 1: [...], 2: [...], ...}
    """
    buckets = defaultdict(list)
    for a, b in combinations(attendees, 2):
        p = norm_pair(a, b)
        buckets[pair_counts.get(p, 0)].append(p)

    # sort pairs within each bucket (stable + nice printing)
    for freq in buckets:
        buckets[freq] = sorted(buckets[freq])

    return dict(sorted(buckets.items()))


def zero_pair_list_by_person(attendees: List[str], pair_counts: Counter) -> Dict[str, List[str]]:
    """
    For each person, list the names of those they've been paired with 0 times
    (restricted to the current attendees list).
    """
    zeros = defaultdict(list)

    for a, b in combinations(attendees, 2):
        if pair_counts.get(norm_pair(a, b), 0) == 0:
            zeros[a].append(b)
            zeros[b].append(a)

    out = {}
    for person in attendees:
        out[person] = sorted(zeros.get(person, []))
    return out


def print_zero_pair_list(zeros_by_person: Dict[str, List[str]], hide_none: bool = False) -> None:
    for person in sorted(zeros_by_person.keys()):
        partners = zeros_by_person[person]
        if not partners and hide_none:
            continue
        if partners:
            print(f"{person}: {', '.join(partners)}")
        else:
            print(f"{person}: (none)")


if __name__ == "__main__":
    # Your session files are in ./data (based on your screenshot),
    # named like 020126, 040925, etc (no .txt extension needed).
    history = load_sessions_from_folder("trainings") # replace with trainings or ghost as needed
    pair_counts = build_pair_counts(history)

    # Sanity check (prevents the “everything is 0 times” confusion)
    print(f"Loaded sessions: {len(history)}")
    print(f"Unique historical pairs: {len(pair_counts)}\n")

    today_attendees = load_attendees("namelist/today.txt")

    # 1) Buckets: 0 times, 1 time, 2 times, ...
    buckets = bucket_pairs_by_frequency(today_attendees, pair_counts)
    for freq, pairs in buckets.items():
        print(f"Paired {freq} times:")
        for a, b in pairs:
            print(f"  {a} - {b}")
        print()

    # 2) Per-person: partners they've paired with 0 times
    print("=== Zero-time partners per person ===")
    zeros_by_person = zero_pair_list_by_person(today_attendees, pair_counts)
    print_zero_pair_list(zeros_by_person, hide_none=False)  # set True to hide "(none)"
