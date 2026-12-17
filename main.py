"""Command-line interface for querying local documents."""

from loader import load_and_chunk
from search import DocumentSearcher


def main():
    chunks = load_and_chunk("data")
    if not chunks:
        print("No .pdf, .txt or .md files found in the 'data' folder.")
        return

    searcher = DocumentSearcher(chunks)
    print(f"Indexed {len(chunks)} chunks. Type a question, or 'exit' to quit.")

    while True:
        query = input("\n> ").strip()
        if query.lower() == "exit":
            break
        if not query:
            continue

        results = searcher.search(query, top_k=3)
        if not results:
            print("No relevant results found.")
            continue

        for rank, (chunk, score) in enumerate(results, start=1):
            print(f"\n[{rank}] Source: {chunk['source']} | Score: {score:.4f}")
            print(chunk["text"])


if __name__ == "__main__":
    main()
