import re
from difflib import SequenceMatcher
from langchain_community.document_loaders import PyPDFLoader

def extract_text_from_pdf(pdf_path: str) -> str:
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    text = " ".join([doc.page_content for doc in docs])
    text = re.sub(r"\s+", " ", text).strip()
    return text

def compare_pdfs(pdf1: str, pdf2: str):
    text1 = extract_text_from_pdf(pdf1)
    text2 = extract_text_from_pdf(pdf2)

    words1 = text1.split()
    words2 = text2.split()

    total_words_old = len(words1)
    total_words_new = len(words2)

    matcher = SequenceMatcher(None, words1, words2)
    changed = 0
    unchanged = 0

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            unchanged += (i2 - i1)
        else:
            changed += max(i2 - i1, j2 - j1)

    return {
        "total_words_old": total_words_old,
        "total_words_new": total_words_new,
        "changed_words": changed,
        "unchanged_words": unchanged,
        "is_changed": changed > 0,
    }
