import os
import pypdf
import docx2txt
import pandas as pd

def get_text_from_file(file_path):
    if file_path.endswith(".pdf"):
        with open(file_path, "rb") as f:
            reader = pypdf.PdfReader(f)
            return " ".join([page.extract_text() for page in reader.pages if page.extract_text()])
    elif file_path.endswith(".docx"):
        return docx2txt.process(file_path)
    elif file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
        return df.to_string()
    elif file_path.endswith((".txt", ".log", ".ps1", ".bat", ".sh")):
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    return ""

def load_documents_from_folder(data_path):
    documents = []
    if not os.path.exists(data_path):
        os.makedirs(data_path)
        return documents

    for file in os.listdir(data_path):
        file_path = os.path.join(data_path, file)
        text = get_text_from_file(file_path)
        if text:
            documents.append({"content": text, "metadata": {"source": file}})
    return documents

def split_docs(documents, chunk_size, chunk_overlap):
    chunks = []
    for doc in documents:
        text = doc["content"]
        if not text: continue
        
        words = text.split()
        for i in range(0, len(words), chunk_size - chunk_overlap):
            chunk_words = words[i:i + chunk_size]
            chunk_text = " ".join(chunk_words)
            if chunk_text.strip():
                chunks.append({"content": chunk_text, "metadata": doc["metadata"]})
    return chunks