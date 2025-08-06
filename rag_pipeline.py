from embedder import model
from vector_db import build_faiss_index, search

def query_rag_pipeline(user_query, embedding_path, top_k=5):
    """
    Retrieves relevant chunks for the user query and builds a prompt for the LLM.
    """
    query_vector = model.encode([user_query])[0]
    index, data = build_faiss_index(embedding_path)
    top_chunks = search(index, data, query_vector, top_k=top_k)
    
    prompt = f"""
You are a university librarian AI. Use the following content extracted from books to answer the user's question.
If the answer is not found in the content, say "I don’t have enough information from the library to answer that."

Content:
{chr(10).join(top_chunks)}

Question:
{user_query}
"""
    return prompt

# Example usage
if __name__ == "__main__":
    embedding_path = r"E:\LLM MVP\data\embeddings.json"
    user_query = "Explain risk-neutral pricing."
    prompt = query_rag_pipeline(user_query, embedding_path)
    print(prompt)