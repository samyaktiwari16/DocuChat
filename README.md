# 📄 DocuChat – Chat with Your PDF 🤖

DocuChat is a FREE AI-powered PDF chatbot that allows users to upload a **PDF** and ask questions based on its content. It uses **LangChain, HuggingFace embeddings, and FAISS vector search** to provide accurate, context-aware answers.

## 🚀 Features

- Upload any PDF file
- Extract and process text automatically
- Semantic search using embeddings
- Ask questions from the PDF
- Fast responses using FAISS vector database
- Completely FREE (No OpenAI API required)

## 🛠️ Tech Stack

- Frontend: Streamlit
- LLM: HuggingFace 
- Embeddings: sentence-transformers (MiniLM)
- Vector DB: FAISS
- Framework: LangChain

## 🧠 How It Works

1. User uploads a PDF
2. Text is extracted using PyPDF2
3. Text is split into smaller chunks
4. Chunks are converted into embeddings
5. Stored in FAISS vector database
6. User asks a question
7. Relevant chunks are retrieved
8. LLM generates answer based on context

### Upload Your PDF

<img width="1917" height="867" alt="Screenshot 2026-07-13 135022" src="https://github.com/user-attachments/assets/38c8bdb1-76ba-4e28-9e76-98594543938a" />

### Output of User_Query

<img width="705" height="837" alt="Screenshot 2026-07-13 135246" src="https://github.com/user-attachments/assets/1615ad2e-a386-4fe3-805f-fe20c52e5e6a" />

### Another Output
<img width="792" height="797" alt="Screenshot 2026-07-12 162746" src="https://github.com/user-attachments/assets/2bf91d8a-cc88-452b-a087-eaa66f97a121" />


## ⚙️ Installation

Clone the repository
```bash
https://github.com/samyaktiwari16/DocuChat.git
```

```bash
pip install -r requirements.txt
```

## ▶️ Run the App

Create Virtual environment
```bash
python -m venv venv
```
Install requirements copy the command from Installation section.

Run main file
```bash
streamlit run main.py
```

## 📽️ Demo Video 

[![Watch Video](https://img.youtube.com/vi/9GZ84kLUG6o/hqdefault.jpg)](https://www.youtube.com/watch?v=9GZ84kLUG6o)

## 💡 Future Improvements
- Chat history (like ChatGPT)
- Source document highlighting
- Better UI/UX
- Deployment on Streamlit Cloud
  
## ⭐ Contribution
Feel free to fork this project and improve it!
If you like it, give it a ⭐ on GitHub.

## 📜 License
This project is open-source and free to use.
