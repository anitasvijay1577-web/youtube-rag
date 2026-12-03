
import streamlit as st
import json
import numpy as np
import faiss

from ingestion.transcript import extract_transcript
from ingestion.chunking import split_into_chunks
from embeddings.embedder import generate_embeddings
from vectorstore.faiss_store import build_faiss_index, save_faiss_index
from rag.retriever import VideoRetriever
from rag.generator import generate_answer


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="VideoMind AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 VideoMind AI")
st.subheader("Chat with any YouTube video")

st.write(
    "Paste a YouTube URL, process its transcript, "
    "and ask questions about the video."
)


# -------------------------------
# SESSION STATE
# -------------------------------

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "video_url" not in st.session_state:
    st.session_state.video_url = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -------------------------------
# VIDEO PROCESSING
# -------------------------------

video_url = st.text_input(
    "Enter YouTube video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("🚀 Process Video"):

    if not video_url.strip():

        st.warning("Please enter a YouTube URL.")

    else:

        try:

            with st.spinner("Extracting transcript..."):

                transcript = extract_transcript(video_url)

            with st.spinner("Splitting transcript into chunks..."):

                chunks = split_into_chunks(
                    transcript,
                    chunk_size=500,
                    overlap=100
                )

            with st.spinner("Generating embeddings..."):

                embeddings = generate_embeddings(chunks)

            with st.spinner("Building vector database..."):

                # Save chunks
                with open(
                    "data/chunks.json",
                    "w",
                    encoding="utf-8"
                ) as file:

                    json.dump(
                        chunks,
                        file,
                        indent=4,
                        ensure_ascii=False
                    )

                # Save embeddings
                np.save(
                    "data/embeddings.npy",
                    embeddings
                )

                # Build FAISS index
                index = build_faiss_index(embeddings)

                save_faiss_index(index)

                # Initialize retriever
                retriever = VideoRetriever(
                    index_path="data/video.index",
                    chunks_path="data/chunks.json"
                )

            st.session_state.retriever = retriever
            st.session_state.video_url = video_url
            st.session_state.chat_history = []

            st.success("Video processed successfully!")

            st.info(
                f"Created {len(chunks)} transcript chunks."
            )

        except Exception as error:

            st.error(f"Processing failed: {error}")


# -------------------------------
# CHAT INTERFACE
# -------------------------------

if st.session_state.retriever is not None:

    st.divider()

    st.header("💬 Ask your video")

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # Accept a new question
    question = st.chat_input(
        "Ask anything about your video..."
    )

    if question:

        # Display user question
        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Retrieve and generate answer
        with st.chat_message("assistant"):

            with st.spinner("Searching video and generating answer..."):

                try:

                    results = st.session_state.retriever.retrieve(
                        question,
                        top_k=4
                    )

                    answer = generate_answer(
                        question,
                        results
                    )

                    st.markdown(answer)

                    st.markdown("**📌 Video sources:**")

                    for result in results:

                        timestamp = int(result["start_time"])

                        video_link = (
                            f"{st.session_state.video_url}"
                            f"&t={timestamp}s"
                        )

                        st.markdown(
                            f"- [Jump to {timestamp}s]({video_link})"
                        )

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as error:

                    st.error(f"Answer generation failed: {error}")

else:

    st.info(
        "First enter a YouTube URL and click Process Video "
        "to start chatting."
    )
