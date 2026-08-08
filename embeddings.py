from sentence_transformers import SentenceTransformer
from extract_text import extract_pdfs
from text_splitter import get_chunks
def generate_embeddings():
    extract_pdfs()
    all_chunks=get_chunks()
    model=SentenceTransformer("all-MiniLM-L6-v2")
    texts=[]
    for chunk in all_chunks:
        texts.append(chunk["text"])
    embeddings=model.encode(texts)
    return all_chunks,embeddings
