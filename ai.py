from pypdf import PdfReader
from google import genai
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
Client=genai.Client(
    api_key=os.getenv("gemini_api_key")
)
st.title("AI PDF Chatbot")
pdf=st.file_uploader("Upload PDF",["pdf"])
ques=st.text_input("Enter a question: ")
prompt="you are PDF assistent.answer only questions related to the uploaded PDF.use only the information available in the PDF. if the question is not realted to the PDF or the answer is not available in the PDF say:Sorry, I can only answer questions related to the content present in the PDF"
if st.button("Submit"):
    read=PdfReader(pdf)
    le=len(read.pages)
    st.write("No.of pages:",le)
    text=""
    for page in read.pages:
        text+=page.extract_text()
    res=Client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[text,prompt,ques],
    )
    st.write("AI Answer:",res.text)