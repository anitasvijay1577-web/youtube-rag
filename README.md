# 🎬 VideoMind AI — Chat with YouTube Videos Using RAG

**VideoMind AI** is an AI-powered YouTube video assistant that allows users to interact with video content through natural language questions.

Instead of watching an entire video to find specific information, users can simply provide a YouTube URL and ask questions. The application extracts the video's transcript, converts it into vector embeddings, retrieves the most relevant information, and uses Google's Gemini API to generate context-aware answers.

Built using **Retrieval-Augmented Generation (RAG)**, VideoMind AI aims to make learning from long-form video content faster, easier, and more interactive.

---

## ✨ Features

- **YouTube Transcript Extraction:** Extracts available transcripts from YouTube videos.
- **Intelligent Text Chunking:** Splits transcripts into smaller, overlapping chunks while preserving timestamps.
- **Semantic Search:** Uses sentence embeddings to understand the meaning behind user queries.
- **Vector Database:** Stores and searches embeddings efficiently using FAISS.
- **AI-Powered Answers:** Uses Google's Gemini API to generate answers based on retrieved transcript content.
- **Timestamp References:** Provides relevant video timestamps so users can jump directly to the source.
- **Interactive Chat Interface:** Provides a simple conversational interface using Streamlit.
- **Context-Aware Responses:** Uses retrieved video content to keep answers grounded in the transcript.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Streamlit | Interactive web interface |
| YouTube Transcript API | Transcript extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector similarity search |
| Google Gemini API | AI-powered answer generation |
| NumPy | Numerical operations and embedding storage |
| python-dotenv | Environment variable management |

---

## 🧠 How It Works

VideoMind AI follows a Retrieval-Augmented Generation architecture.

### RAG Pipeline

1. **Video Input:** The user provides a YouTube video URL.
2. **Transcript Extraction:** The application extracts the available transcript.
3. **Text Chunking:** The transcript is divided into smaller chunks with overlapping content.
4. **Embedding Generation:** Sentence Transformers converts each chunk into a numerical vector.
5. **Vector Storage:** FAISS stores the vectors and enables efficient similarity searches.
6. **Query Processing:** The user's question is converted into an embedding.
7. **Information Retrieval:** FAISS retrieves the most relevant transcript chunks.
8. **Answer Generation:** Gemini receives the question and retrieved context and generates an answer.
9. **Source References:** Relevant timestamps are displayed so users can navigate to the original video.

### Architecture

```text
             YouTube Video URL
                     |
                     v
          Transcript Extraction
                     |
                     v
              Text Chunking
                     |
                     v
           Embedding Generation
                     |
                     v
              FAISS Index
                     |
                     |
              User Question
                     |
                     v
           Query Embedding
                     |
                     v
           Similarity Search
                     |
                     v
          Relevant Text Chunks
                     |
                     v
             Gemini API
                     |
                     v
              AI Answer
                     |
                     v
          Answer + Timestamps
```

---

## 📁 Project Structure

```text
youtube-rag/
│
├── app.py
│
├── ingestion/
│   ├── transcript.py
│   └── chunking.py
│
├── embeddings/
│   └── embedder.py
│
├── vectorstore/
│   └── faiss_store.py
│
├── rag/
│   ├── retriever.py
│   └── generator.py
│
├── data/
│   └── Generated files (not committed)
│
├── .env
├── .gitignore
└── requirements.txt
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `app.py` | Runs the Streamlit application |
| `ingestion/transcript.py` | Extracts YouTube transcripts |
| `ingestion/chunking.py` | Splits transcripts into overlapping chunks |
| `embeddings/embedder.py` | Generates semantic embeddings |
| `vectorstore/faiss_store.py` | Builds and manages the FAISS index |
| `rag/retriever.py` | Retrieves relevant transcript chunks |
| `rag/generator.py` | Generates answers using Gemini |

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/youtube-rag.git
```

Navigate into the project directory:

```bash
cd youtube-rag
```

### 2. Create a Conda Environment

```bash
conda create -n youtube-rag python=3.11
```

Activate the environment:

```bash
conda activate youtube-rag
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🚀 How to Use

1. Launch the application.
2. Paste a YouTube video URL into the input field.
3. Click **Process Video**.
4. Wait for transcript extraction, chunking, embedding generation, and FAISS indexing.
5. Once processing is complete, enter a question in the chat interface.
6. Receive an AI-generated answer with relevant video timestamps.
7. Click a timestamp reference to jump to the corresponding section of the video.

---

## 🔍 Example Queries

After processing a video, users can ask questions such as:

- What is the main topic discussed in this video?
- Explain the concept introduced by the speaker.
- What are the key takeaways?
- Which tools or technologies are mentioned?
- Summarize the important points discussed.
- At what timestamp does the speaker explain a particular concept?

The assistant uses retrieved transcript information to generate its answers rather than relying solely on the language model's general knowledge.

---

## 🔐 Security and Configuration

- API keys are stored in environment variables using `.env`.
- Sensitive configuration files should never be committed to GitHub.
- Generated transcript data, embeddings, and FAISS index files are excluded from version control.
- The application requires a valid Gemini API key for answer generation.

---

## ⚠️ Current Limitations

- Transcript extraction depends on captions being available and accessible for the YouTube video.
- Answer quality depends on transcript quality and retrieval relevance.
- Gemini API availability and rate limits may affect answer generation.
- Video processing currently happens locally.
- The current implementation is designed as a single-user prototype rather than a production multi-user deployment.

---

## 🔮 Future Improvements

- [ ] Automatic speech recognition for videos without captions using Faster-Whisper.
- [ ] Support for multiple videos and persistent video libraries.
- [ ] Improved semantic retrieval and reranking.
- [ ] Conversation memory for better multi-turn interactions.
- [ ] Support for multilingual transcripts and questions.
- [ ] Better source citations with clickable timestamps.
- [ ] Cloud deployment and scalable vector storage.
- [ ] Improved error handling and API retry mechanisms.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 👩‍💻 Author

**PRACHI MAURYA**

GitHub: ((https://github.com/anitasvijay1577-web))

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, RAG, FAISS, Sentence Transformers, and Gemini.**
