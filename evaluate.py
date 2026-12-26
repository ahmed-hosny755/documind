from src.llm import ask_llm
from src.store import get_collection, search_chunks

CASES = [
    ("How many annual leave days do employees get?", "21", 1),
    ("How many unused leave days can be carried over?", "5", 1),
    ("How many days per week can I work remotely?", "2", 2),
    ("What is the minimum password length?", "12", 3),
    ("How quickly must a lost laptop be reported?", "2 hours", 3),
    ("What is the salary of a manager?", "don't know", None),
]

collection = get_collection()
retrieval_hits = answer_hits = 0

for question, expected, page in CASES:
    chunks = search_chunks(question, collection)
    context = "\n\n".join(f"[{i}] {c['text']}" for i, c in enumerate(chunks, start=1))
    answer = ask_llm(question, context)
    found = page is not None and bool(chunks) and chunks[0]["page"] == page
    correct = expected in " ".join(answer.lower().split()).replace("’", "'")
    retrieval_hits += found
    answer_hits += correct
    print(f"{'PASS' if correct else 'FAIL'} | {question} -> {answer}")

answerable = sum(page is not None for _, _, page in CASES)
print(f"\nRetrieval top-1: {retrieval_hits}/{answerable}")
print(f"Answer accuracy: {answer_hits}/{len(CASES)}")