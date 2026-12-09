from langchain_ollama import ChatOllama
from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import retrieve

llm = ChatOllama(model="qwen2.5:1.5b")

def ask(question, context):
    prompt = f"Answer from the context, context: {context}, question: {question}"
    answer = llm.invoke(prompt)
    return answer.content

if __name__ == "__main__":
    text = load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf")
    texts = split_text(text)
    store = build_vector_store(texts)

    print("Chat with your PDF: type 'exit'")

    while True:
        question = input("question: ")
        if question.lower() == "exit":
            break
        print(ask(question, retrieve(store, question)))