from sentence_transformers import SentenceTransformer
import numpy as np
import json
import os

# Initialize the model once
model = SentenceTransformer('all-MiniLM-L6-v2')

def embed_chunks(chunks):
    """
    Generate embeddings for a list of text chunks.
    Returns a numpy array of embeddings.
    """
    embeddings = model.encode(chunks, convert_to_numpy=True)
    return embeddings

def save_embeddings(chunks, embeddings, path="data/embeddings/embeddings.json"):
    """
    Save chunks and their embeddings to a JSON file.
    Ensures the output directory exists.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = [{"text": chunk, "embedding": emb.tolist()} for chunk, emb in zip(chunks, embeddings)]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# Example usage
if __name__ == "__main__":
    from text_chunker import chunk_text

    input_path = r"E:\LLM MVP\data\Dynamic_asset_pricing_thory.txt"
    output_path = r"E:\LLM MVP\data\embeddings.json"

    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = chunk_text(text)
    print(f"Number of chunks: {len(chunks)}")

    embeddings = embed_chunks(chunks)
    save_embeddings(chunks, embeddings, path=output_path)
    print(f"Embeddings saved to {output_path}")