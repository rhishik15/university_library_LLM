import fitz  # PyMuPDF
import os

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# Save as .txt
def save_text(text, output_path):
    # Ensure the output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)

# Example usage
if __name__ == "__main__":
    pdf = r"E:\LLM MVP\data\Dynamic Asset Pricing Theory - Duffie.pdf"
    output = r"E:\LLM MVP\data\Dynamic_asset_pricing_thory.txt"  # Output will be in the data folder
    text = extract_text_from_pdf(pdf)
    save_text(text, output)
    print(f"Text extracted and saved to {output}")