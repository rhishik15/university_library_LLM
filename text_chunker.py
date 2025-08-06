import spacy
import os

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

def chunk_text(text, max_tokens=300):
    """
    Splits input text into sentence-based chunks using spaCy,
    limiting each chunk to a maximum number of tokens.
    """
    doc = nlp(text)
    sentences = [sent.text.strip() for sent in doc.sents]

    chunks, current_chunk = [], []
    current_len = 0

    for sentence in sentences:
        token_count = len(sentence.split())
        if current_len + token_count <= max_tokens:
            current_chunk.append(sentence)
            current_len += token_count
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentence]
            current_len = token_count

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


if __name__ == "__main__":
    # 📂 Input file path
    file_path = r"E:\LLM MVP\data\Dynamic_asset_pricing_thory.txt"

    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        exit(1)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read().strip()
    except UnicodeDecodeError:
        print("⚠️ UTF-8 decoding failed. Trying 'utf-8-sig' fallback...")
        with open(file_path, "r", encoding="utf-8-sig") as f:
            text = f.read().strip()

    # Clean up any extra whitespace lines
    text = "\n".join([line for line in text.splitlines() if line.strip()])

    # 🚀 Run chunking
    chunks = chunk_text(text)

    print(f"✅ Total chunks created: {len(chunks)}")
    print("🧩 First chunk preview:\n")
    print(chunks[0])
