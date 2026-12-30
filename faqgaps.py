"""Find patron questions that no FAQ entry covers, grouped by topic.

Usage: python faqgaps.py questions.csv faqs.csv
questions.csv needs a "question" column; faqs.csv needs a "question" column
and may have an "answer" column.
"""
import csv
import math
import re
import sys
from collections import Counter

COVERED = 0.30   # similarity to the closest FAQ above this counts as covered
SAME_TOPIC = 0.30

STOP = set("a an and are at be by can do does for from get have how i if in is it me my of on or "
           "our the there to was we what when where which who why will with you your".split())


def words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in found if w not in STOP]


def weigher(documents):
    total = len(documents)
    seen = Counter(w for d in documents for w in set(words(d)))

    def vector(text):
        counts = Counter(words(text))
        v = {w: n * (math.log((total + 1) / (seen[w] + 1)) + 1) for w, n in counts.items()}
        length = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / length for w, x in v.items()}
    return vector


def similar(a, b):
    return sum(x * b.get(w, 0) for w, x in a.items())


def gaps(questions, faqs):
    """faqs is a list of (question, answer). Returns groups, biggest first."""
    vector = weigher(questions + [q + " " + a for q, a in faqs])
    faq_vectors = [vector(q) for q, _ in faqs] + [vector(q + " " + a) for q, a in faqs]
    groups = []
    for question in questions:
        v = vector(question)
        if not v or any(similar(v, f) >= COVERED for f in faq_vectors):
            continue
        best = max(groups, key=lambda g: similar(v, g["vector"]), default=None)
        if best and similar(v, best["vector"]) >= SAME_TOPIC:
            best["questions"].append(question)
        else:
            groups.append({"vector": v, "questions": [question]})
    return sorted((g["questions"] for g in groups), key=len, reverse=True)


def column(path, name):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [row.get(name) or "" for row in csv.DictReader(f)]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    asked = column(sys.argv[1], "question")
    faqs = list(zip(column(sys.argv[2], "question"), column(sys.argv[2], "answer")))
    result = gaps(asked, faqs)
    print(f"{len(asked)} questions, {sum(map(len, result))} not covered by the FAQ\n")
    for group in result:
        if len(group) > 1:
            print(f"Asked {len(group)} times, for example: {group[0]}")
            for other in group[1:3]:
                print(f"    also: {other}")
