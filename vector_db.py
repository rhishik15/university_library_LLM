import faiss
import numpy as np
import json

def build_faiss_index(embedding_path):
    """
    Loads embeddings from a JSON file and builds a FAISS index.
    Returns the index and the original data.
    """
    with open(embedding_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    embeddings = np.array([item["embedding"] for item in data]).astype('float32')
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index, data

def search(index, data, query_vector, top_k=5):
    """
    Searches the FAISS index for the top_k most similar chunks to the query_vector.
    Returns the list of top matching text chunks.
    """
    D, I = index.search(np.array([query_vector]).astype('float32'), top_k)
    results = [data[i]["text"] for i in I[0]]
    return results

# Example usage
if __name__ == "__main__":
    from embedder import model

    embedding_path = r"E:\LLM MVP\data\embeddings.json"
    index, data = build_faiss_index(embedding_path)

    user_query = "Explain risk-neutral pricing."
    query_vector = model.encode([user_query])[0]

    top_chunks = search(index, data, query_vector, top_k=5)
    print("Top relevant chunks:")
    for i, chunk in enumerate(top_chunks, 1):
        print(f"{i}. {chunk}")