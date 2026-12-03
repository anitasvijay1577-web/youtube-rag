
def split_into_chunks(transcript, chunk_size=500, overlap=100):
    """
    Split transcript into overlapping word-based chunks.

    Each chunk retains its original video timestamps.
    """

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    # Store every word along with its video timestamp.
    words = []

    for segment in transcript:
        segment_words = segment["text"].split()

        for word in segment_words:
            words.append({
                "word": word,
                "start": segment["start"],
                "end": segment["start"] + segment.get("duration", 0)
            })

    chunks = []
    step = chunk_size - overlap

    for start_index in range(0, len(words), step):

        end_index = min(start_index + chunk_size, len(words))

        selected_words = words[start_index:end_index]

        if not selected_words:
            break

        chunk_text = " ".join(
            item["word"] for item in selected_words
        )

        chunks.append({
            "text": chunk_text,
            "start_time": selected_words[0]["start"],
            "end_time": selected_words[-1]["end"]
        })

        if end_index == len(words):
            break

    return chunks


if __name__ == "__main__":

    from ingestion.transcript import extract_transcript

    video_url = input("Enter YouTube video URL: ")

    transcript = extract_transcript(video_url)

    chunks = split_into_chunks(
        transcript,
        chunk_size=500,
        overlap=100
    )

    print(f"\nTotal chunks created: {len(chunks)}")

    for i, chunk in enumerate(chunks[:3]):

        print(f"\n--- CHUNK {i + 1} ---")
        print(f"Start: {chunk['start_time']:.2f}s")
        print(f"End: {chunk['end_time']:.2f}s")
        print(f"Text: {chunk['text'][:300]}...")

    # Save chunks
    import json

    with open("data/chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print("\nChunks saved successfully!")
