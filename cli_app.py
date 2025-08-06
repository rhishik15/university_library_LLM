import argparse
from rag_pipeline import query_rag_pipeline
from math_solver import solve_math_expression

def main():
    parser = argparse.ArgumentParser(description="Offline University Library AI Assistant")
    parser.add_argument("--ask", type=str, help="Ask an academic question")
    parser.add_argument("--solve", type=str, help="Solve a math expression")
    parser.add_argument("--embed_path", type=str, default="data/embeddings/embeddings.json")

    args = parser.parse_args()

    if args.ask:
        prompt = query_rag_pipeline(args.ask, args.embed_path)
        print("\n🧠 PROMPT TO FEED LLM:\n")
        print(prompt)

    if args.solve:
        result = solve_math_expression(args.solve)
        print("\n🧮 SOLUTION:\n")
        print(result)

if __name__ == "__main__":
    main()
