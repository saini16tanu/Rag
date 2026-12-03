from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf
# ek ka fun ban lo dusre m krne ka 
def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=100 , chunk_overlap=20)
    chunks = splitter.create_documents([text])
    return chunks
# chunk size 100 overlap 20 document bna do 
if __name__ == "__main__":
    chunks = split_text(load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf"))
    print(len(chunks))
    print(chunks[0].page_content)
     

# working or not split and len bta do content bhi bta do 