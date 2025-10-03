import streamlit as st
from pypdf import PdfReader
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Note Summarizer",
    page_icon=":memo:",
    layout="wide",
)

st.title("AI Learning Tutor")
st.write("This app is an AI tutor that explains upload course notes in differnt levels(Beginner/Immediate/Advanced).")

col1, col2, col3 = st.columns(3)
uploaded_file = col1.file_uploader(
    "upload a PDF file of your notes below.",
    accept_multiple_files=False,
    type="pdf"
)

if uploaded_file:
    reader = PdfReader(uploaded_file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    lvl = col2.radio("Choose your learning level:", ["Beginner","Intermidate", "Expert"])

    if col2.button("Summarize Notes"):
        from note_summarizer import notes_summary
        result = notes_summary.invoke({"page_content": pdf_text, "lvl": lvl})
        col2.write(result["summary"])
                                      

