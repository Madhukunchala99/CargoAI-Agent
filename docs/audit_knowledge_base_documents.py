
import csv
import hashlib
from pathlib import Path

INDEX_FILE = Path("data/raw/14_knowledge_base_index.csv")
KB_FOLDER = Path("data/raw/knowledge_base_documents")

with open(INDEX_FILE, "r", encoding="utf-8-sig", newline="") as f:
    documents = list(csv.DictReader(f))

print("========== KNOWLEDGE BASE DOCUMENT AUDIT ==========")

print("Indexed documents:", len(documents))

missing = []
empty = []
short = []
duplicates = {}
total_words = 0

for doc in documents:
    filename = doc["file_name"]
    path = KB_FOLDER / filename

    if not path.exists():
        missing.append(filename)
        continue

    content = path.read_text(encoding="utf-8").strip()

    if not content:
        empty.append(filename)
        continue

    words = content.split()
    word_count = len(words)
    headings = [
        line for line in content.splitlines()
        if line.strip().startswith("#")
    ]

    total_words += word_count

    if word_count < 300:
        short.append((filename, word_count))

    content_hash = hashlib.md5(
        content.lower().encode("utf-8")
    ).hexdigest()

    duplicates.setdefault(content_hash, []).append(filename)

    print("\nDocument:", filename)
    print("Title:", doc["title"])
    print("Words:", word_count)
    print("Headings:", len(headings))
    print("File size:", path.stat().st_size, "bytes")

print("\n========== SUMMARY ==========")

print("Indexed documents:", len(documents))
print("Total words:", total_words)
print("Average words per document:",
      round(total_words / max(len(documents) - len(missing), 1), 2))

print("\nMissing documents:", len(missing))
print(missing)

print("\nEmpty documents:", len(empty))
print(empty)

print("\nShort documents (below 300 words):", len(short))
for item in short:
    print(item)

print("\nDuplicate content groups:")
duplicate_groups = [
    files for files in duplicates.values() if len(files) > 1
]
print(duplicate_groups)

indexed_names = {doc["file_name"] for doc in documents}

actual_names = {
    p.name for p in KB_FOLDER.glob("*.md")
}

unindexed = actual_names - indexed_names

print("\nUnindexed Markdown files:", len(unindexed))
print(sorted(unindexed))

print("\nActual Markdown files:", len(actual_names))

print("\n========== AUDIT COMPLETE ==========")
