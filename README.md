---
# 🤖 RAG Smart Knowledge Assistant

Welcome to **RAG Smart Knowledge Assistant** — an AI-powered assistant that combines **local knowledge retrieval** with **web search fallback** to answer your questions intelligently. This project demonstrates a **real-world Retrieval-Augmented Generation (RAG) system** using **FAISS**, **FLAN-T5**, and **SerpAPI**.

---

## 🌟 Features

- **Document-Based RAG**: Retrieves information from your local documents (PDFs, TXT) for **fast and accurate answers**.
- **SerpAPI Fallback**: For unknown queries, the bot automatically fetches **up-to-date information from the web**.
- **Interactive Console & Web UI**: Type your questions in the console, or launch a **Gradio interface** for a sleek web experience.
- **Multi-Source Knowledge**: Combines **local knowledge base** with **online resources** for context-aware answers.
- **Resume-Ready Project**: Showcases **NLP, embeddings, vector search, and AI integration skills**.

---

## 🛠️ Tech Stack

- LangChain + LangChain Community  
- FAISS (vector store)  
- HuggingFace Transformers (FLAN-T5)  
- SerpAPI (web search fallback)  
- PyPDF2 (PDF reading)  
- Gradio (web interface)  

---

## 📁 Project Structure

```

RAG\_Smart\_Assistant/
├── data/                     # Documents (PDFs, TXT)
│   ├── doc1.txt
│   ├── doc2.txt
├── main.py                   # Main script
├── requirements.txt          # Dependencies
└── README.md                 # Project overview

````

---

## ⚡ Setup Instructions

1. **Clone the repository**:

```bash
git clone <your-repo-url>
cd RAG_Smart_Assistant
````

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Add documents**: Place TXT/PDF files in `data/`.

4. **Set SerpAPI key**: In `main.py`:

```python
serpapi_api_key = "YOUR_SERPAPI_KEY_HERE"  # Replace with your own SerpAPI key
```

> ⚠️ Do **not** share your real API key publicly.

5. **Run the bot**:

```bash
python main.py
```

6. **Optional Gradio UI**:

* Uncomment Gradio section in `main.py`
* Launch web interface:

```bash
python main.py
```

---

## 📝 Example Queries

* “What is AI?”
* “Explain Retrieval-Augmented Generation (RAG)”
* “What is FAISS?”
* “How does FLAN-T5 work?”

---

## 💡 Why This Project Is Innovative

* Hybrid knowledge retrieval: offline documents + online search.
* Context-aware responses: answers based on relevant info, not just pre-trained knowledge.
* Resume-ready demonstration of **AI, RAG, vector search, and API integration skills**.

---

## 📈 Future Enhancements

* Multi-turn conversation memory
* Support for more document types (Word, CSV)
* Public web deployment
* Integration with larger LLMs

---

## 🔗 References

* [LangChain Documentation](https://python.langchain.com/)
* [FAISS Library](https://github.com/facebookresearch/faiss)
* [HuggingFace Transformers](https://huggingface.co/transformers/)
* [SerpAPI](https://serpapi.com/)

---

## 👨‍💻 Author

**Geethapriya S.L.** – B.Tech AI & Data Science

* GitHub: [https://github.com/Geethapriya2815(Geethapriya2815)
* LinkedIn: [https://www.linkedin.com/in/geethapriya-s-l/](geethapriya-s-l)

```

---


```
