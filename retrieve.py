from load import load_pdf
from split import split_text
from embed import build_vector_store

def retrieve(store, question, k=3):
    results = store.similarity_search(question, k=k)
    context = ""
    for r in results:
        context += r.page_content + "\n"
    return context

if __name__ == "__main__":
    store = build_vector_store(split_text(load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf")))
    question = input("question: ")
    print(retrieve(store, question))