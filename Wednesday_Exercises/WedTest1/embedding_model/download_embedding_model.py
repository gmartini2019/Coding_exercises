from sentence_transformers import SentenceTransformer


def download_embedding_model():
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    return embedding_model