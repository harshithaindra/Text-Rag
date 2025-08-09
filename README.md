# Caramel AI – RAG Chatbot 🍬🤖

An AI chatbot powered by **Gemini 2.5 Flash** with Retrieval-Augmented Generation (RAG) to answer questions based on an external text file.  
It automatically downloads a context file from a given URL, extracts the content, and uses it to provide accurate, context-aware responses.

---

## 🚀 Features
- **RAG-powered** — answers based only on the given context.
- Fetches and processes external `.txt` data automatically.
- Session memory support for multi-turn conversations.
- Clean **Gradio** web interface with custom branding.

---

## 📂 Project Structure
```plaintext
RAGChatbot/
│
├── app.py           # Main Gradio interface for the chatbot
├── text_rag.py      # RAG logic and Gemini API integration
├── requirements.txt # Project dependencies
└── README.md        # Project documentation
