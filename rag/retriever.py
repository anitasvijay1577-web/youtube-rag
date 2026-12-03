
import json
import numpy as np
import faiss

from embeddings.embedder import model


class VideoRetriever:

    def __init__(self, index_path, chunks_path):

        print("Initializing retriever...")

        # Load FAISS index
        self.index = faiss.read_index(index_path)

        # Load transcript chunks
        with open(chunks_path, "r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        print("Retriever initialized successfully!")

    def retrieve(self, question, top_k=4):

        # Convert question into an embedding
        query_embedding = model.encode(
            [question],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        )

        # Search FAISS
        scores, indices = self.index.search(
            query_embedding,
            min(top_k, len(self.chunks))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx == -1:
                continue

            results.append({
                "text": self.chunks[idx]["text"],
                "start_time": self.chunks[idx]["start_time"],
                "end_time": self.chunks[idx]["end_time"],
                "similarity": float(score)
            })

        return results


if __name__ == "__main__":

    retriever = VideoRetriever(
        index_path="data/video.index",
        chunks_path="data/chunks.json"
    )

    question = input("\nAsk something about your video: ")

    results = retriever.retrieve(question, top_k=4)

    print("\nRetrieved information:\n")

    for i, result in enumerate(results):

        print(f"\n--- RESULT {i + 1} ---")
        print(f"Similarity: {result['similarity']:.4f}")
        print(f"Timestamp: {result['start_time']:.2f}s")
        print(result["text"][:400])
