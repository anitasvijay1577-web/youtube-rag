
import os

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_answer(question, retrieved_chunks):
    """
    Generate an answer using the question and retrieved video content.
    """

    if not retrieved_chunks:
        return "I could not find relevant information in this video."

    # Combine retrieved chunks into context
    context = ""

    for i, chunk in enumerate(retrieved_chunks):

        context += f"""
        SOURCE {i + 1}
        Timestamp: {chunk['start_time']:.2f} seconds
        Content: {chunk['text']}
        """

    # Construct prompt
    prompt = f"""
    You are a helpful YouTube video assistant.

    Answer the user's question using ONLY the
    information provided in the video transcript below.

    Rules:
    1. Do not invent information.
    2. If the answer is not present in the transcript,
       clearly say that the video does not provide
       enough information.
    3. Explain the answer in simple and understandable language.
    4. Mention relevant video timestamps in your answer.

    VIDEO TRANSCRIPT:
    {context}

    USER QUESTION:
    {question}

    ANSWER:
    """

    # Generate response
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    from rag.retriever import VideoRetriever

    # Initialize retriever
    retriever = VideoRetriever(
        index_path="data/video.index",
        chunks_path="data/chunks.json"
    )

    question = input("\nAsk a question about your video: ")

    print("\nSearching video content...")

    # Retrieve relevant chunks
    results = retriever.retrieve(
        question,
        top_k=4
    )

    print("Generating answer using Gemini...")

    # Generate answer
    answer = generate_answer(
        question,
        results
    )

    print("\n========== AI ANSWER ==========\n")

    print(answer)

    print("\n===============================")
