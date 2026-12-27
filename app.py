import streamlit as st
from google import genai
from pypdf import PdfReader

st.set_page_config(page_title="PDF Chat Assistant", page_icon="📄", layout="centered")
st.title("📄 PDF / Notes Chat Assistant")
st.caption("Upload any PDF (notes, slides, thesis chapter) and ask questions using Gemini AI.")

# Sidebar for API Key
with st.sidebar:
    st.header("Setup")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    st.markdown("[Get a free Gemini API key](https://aistudio.google.com/app/apikey)")
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

# Extract text from PDF
def extract_pdf_text(file):
    reader = PdfReader(file)
    full_text = ""
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        full_text += f"\n--- Page {i + 1} ---\n{text}"
    return full_text

if uploaded_file:
    if "pdf_name" not in st.session_state or st.session_state.pdf_name != uploaded_file.name:
        with st.spinner("Reading PDF..."):
            st.session_state.pdf_text = extract_pdf_text(uploaded_file)
            st.session_state.pdf_name = uploaded_file.name
            st.session_state.messages = []
        st.success(f"Loaded **{uploaded_file.name}**!")

    # Display chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_question = st.chat_input("Ask anything about this PDF...")
    if user_question:
        if not api_key:
            st.warning("Please enter your Gemini API Key in the sidebar first.")
        else:
            st.session_state.messages.append({"role": "user", "content": user_question})
            with st.chat_message("user"):
                st.markdown(user_question)

            prompt = f"""You are a helpful study assistant. Answer the user's question ONLY using the PDF content below.
Always mention the page number(s) where you found the answer. If the answer is not in the PDF, say you couldn't find it in the document.

PDF Content:
{st.session_state.pdf_text[:30000]}

Question: {user_question}
"""
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        client = genai.Client(api_key=api_key)
                        response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                        )

                        answer = response.text
                    except Exception as e:
                        answer = f"Error: {e}"
                    st.markdown(answer)

            st.session_state.messages.append({"role": "assistant", "content": answer})
else:
    st.info("👈 Upload a PDF from the sidebar to start chatting.")
