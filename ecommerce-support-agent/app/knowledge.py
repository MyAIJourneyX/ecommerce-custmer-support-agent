"""Keyword search over knowledge/*.md. Upgrade to embeddings with pgvector."""
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "knowledge"
STOP = {"the", "a", "an", "is", "are", "what", "how", "do", "i", "my", "of", "to", "can", "your"}


def words(text):
    return set(re.findall(r"[a-z]+", text.lower())) - STOP


def search(question, limit=2):
    query = words(question)
    scored = []
    for path in sorted(FOLDER.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        score = len(query & words(text))
        if score:
            scored.append((score, text))
    scored.sort(reverse=True)
    return "\n\n".join(t for _, t in scored[:limit]) or "No matching policy. Offer a support case."
