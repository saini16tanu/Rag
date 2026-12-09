from load import load_pdf
from split import split_text
from embed import build_vector_store
from ask import ask
import time

pdf_path = "/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf"

GOLDEN_SET = [
    ("What does input() return?",
     "string",
     "input() returns a string"),

    ("What does break do in Python?",
     "exits a loop",
     "break exits a loop"),

    ("What does continue do in Python?",
     "skips the current iteration",
     "continue skips the current iteration")
]

store = build_vector_store(split_text(load_pdf(pdf_path)))

hits, rrs, grounded, correctness, times = [], [], [], [], []

for question, ref_answer, ref_chunk in GOLDEN_SET:
    start = time.time()

    chunks = store.similarity_search(question, k=3)
    context = "\n\n".join(c.page_content for c in chunks)

    answer = ask(question, context)

    times.append(time.time() - start)

    rank = next(
        (i for i, c in enumerate(chunks, 1)
         if ref_chunk.lower() in c.page_content.lower()),
        None
    )

    hits.append(1 if rank else 0)
    rrs.append(1 / rank if rank else 0)
    grounded.append(1 if ref_chunk.lower() in context.lower() else 0)
    correctness.append(1 if ref_answer.lower() in answer.lower() else 0)

print(f"Question: {question}")
print(f"Answer: {answer}")
print(f"Context: {context}")
print(f"Rank: {rank}")
print(f"Hits: {hits}")
print(f"RRs: {rrs}")
print(f"Grounded: {grounded}")
print(f"Correctness: {correctness}")
print(f"Times: {times}")