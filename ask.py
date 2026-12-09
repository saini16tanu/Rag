import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import retrieve

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-3.5-flash-lite")

def ask(question , context):
    prompt = ("answer from the context , context :{context} ,question :{question}")
    answer = llm.invoke(prompt)
    return answer.content

if __name__ == "__main__" :
    text = load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf")
    texts = split_text(text)
    store = build_vector_store(texts)
    print("chat with your pdf : type 'exit.")

while True:
    question = input("question:")
    if question.lower() == "exit":
        break
    print(ask(question , retrieve(store,question)))