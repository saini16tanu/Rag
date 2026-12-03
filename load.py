from pypdf import PdfReader
def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# function main task for chatbot read krke text m add krta rhega
if __name__ == "__main__":
    text = load_pdf("/Users/tanusaini/Python_/python_2/sample pdf/Python_Exam_Revision.pdf")
    print(text[0:300])
    # 300 word dikhe
    # abhi error bta dooooooooo(chal bhi rh ah ya nhi )