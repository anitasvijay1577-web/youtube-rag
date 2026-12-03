
import json
import numpy as np
import faiss

from embeddings.embedder import model


def build_faiss_index(embeddings):
    """
    Create a FAISS index using cosine similarity.
    """

    # Get embedding dimensions
    dimension = embeddings.shape[1]

    # Create an inner-product index
    index = faiss.IndexFlatIP(dimension)

    # FAISS expects float32 vectors
    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    # Add vectors to the index
    index.add(embeddings)

    return index


def save_faiss_index(index):
    """
    Save FAISS index to disk.
    """

    faiss.write_index(
        index,
        "data/video.index"
    )


def load_faiss_index():
    """
    Load previously saved FAISS index.
    """

    return faiss.read_index(
        "data/video.index"
    )


def search_faiss(query, index, chunks, top_k=4):
    """
    Find the most relevant transcript chunks.
    """

    # Convert user question into an embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    # Search the FAISS index
    scores, indices = index.search(
        query_embedding,
        min(top_k, len(chunks))
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": chunks[idx]["text"],
            "start_time": chunks[idx]["start_time"],
            "end_time": chunks[idx]["end_time"],
            "similarity": float(score)
        })

    return results


if __name__ == "__main__":

    print("Loading embeddings...")

    embeddings = np.load("data/embeddings.npy")

    with open("data/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    print("Building FAISS index...")

    index = build_faiss_index(embeddings)

    save_faiss_index(index)

    print("FAISS index saved successfully!")

    # Test the search functionality
    query = input("\nAsk a question about your video: ")

    results = search_faiss(
        query,
        index,
        chunks,
        top_k=4
    )

    print("\nMost relevant transcript chunks:\n")

    for i, result in enumerate(results):

        print(f"\n--- RESULT {i + 1} ---")

        print(f"Similarity: {result['similarity']:.4f}")

        print(f"Timestamp: {result['start_time']:.2f}s")

        print(f"Text: {result['text'][:400]}")

