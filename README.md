# PDF / Notes Chat Assistant (Mini RAG App)

An AI-powered document Q&A app built with **Streamlit** and the **Google Gemini API (`google-genai`)**. Upload any PDF (lecture slides, notes, or thesis chapter) and ask questions to get grounded answers with page references.

## Features
- Upload any PDF directly from the sidebar
- Automatic page-by-page text extraction using `pypdf`
- Grounded answers strictly based on the uploaded document with page numbers
- Session-based chat history UI
- Secure sidebar input for your own Gemini API key (never hardcoded)

## Tech Stack
- Python
- Streamlit
- Google Gemini API (`google-genai` / `gemini-3.5-flash-lite`)
- pypdf

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
