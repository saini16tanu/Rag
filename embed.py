from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()

def build_vector_store(chunks):
    embedding = OllamaEmbeddings(model="nomic-embed-text")
    vector_store = InMemoryVectorStore.from_texts(
        texts=[chunk.page_content for chunk in chunks],
        embedding=embedding,
    )
    return vector_store

if __name__ == "__main__":
    chunks = split_text(load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf"))
    store = build_vector_store(chunks)
    print(store)
    


