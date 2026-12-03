
import json
import numpy as np

from sentence_transformers import SentenceTransformer


# Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded successfully!")


def generate_embeddings(chunks):
    """
    Convert transcript chunks into numerical vectors.
    """

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":

    # Load previously generated chunks
    with open("data/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    print(f"\nTotal chunks: {len(chunks)}")

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    print("\nEmbeddings generated successfully!")

    print("Embedding shape:", embeddings.shape)

    # Save embeddings
    np.save("data/embeddings.npy", embeddings)

    print("\nEmbeddings saved to data/embeddings.npy")

    # Display the first embedding
    print("\nFirst embedding (first 10 values):")
    print(embeddings[0][:10])
