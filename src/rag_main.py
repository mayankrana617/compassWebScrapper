import requests, time
import PyPDF2

API_URL = "http://localhost:1234/v1"

def extract_text_from_pdf(path):
    """Extract text content from PDF file"""
    with open(path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
    return text

def ask_with_context(document_text, question):
    """Ask question with document context"""
    prompt = f"""Based on the following document content, please answer the question.

Document Content:
{document_text}

Question: {question}

Answer:"""

    payload = {
        "model": "openai/gpt-oss-20b",
        "messages": [{"role": "user", "content": prompt}]
    }
    r = requests.post(f"{API_URL}/chat/completions", json=payload)
    return r.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    # 1️⃣ Extract text from PDF
    pdf_path = "/Users/mayank/Downloads/mayank_rana_salary_2024-25.pdf"
    document_text = extract_text_from_pdf(pdf_path)
    print(f"✅ Document text extracted ({len(document_text)} characters)")

    # 2️⃣ Ask question with context
    question = "What is the total tax deducted from my salary?"
    answer = ask_with_context(document_text, question)
    print("\n🗣️  Answer:\n", answer)