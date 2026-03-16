from dotenv import load_dotenv

load_dotenv()

import streamlit as st
import os
import io
import base64
from PIL import Image
import pdf2image
import google.generativeai as genai
for model in genai.list_models():
    print(model.name)

genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))


def get_gemini_response(prompt,pdf_content,input):
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content([prompt,pdf_content[0],input])
    return response.text

def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        ## converting pdf to image
        images = pdf2image.convert_from_bytes(uploaded_file.read())

        first_page = images[0]

        #Convert into bytes
        img_byte_arr = io.BytesIO()
        first_page.save(img_byte_arr,format= 'JPEG')
        img_byte_arr = img_byte_arr.getvalue()

        pdf_parts = [
            {
                "mime_type": "image/jpeg",
                "data": base64.b64encode(img_byte_arr).decode()   # encode to base 64
            }
        ]
        return pdf_parts
    else:
        raise FileNotFoundError("No file Uploaded")
    

##Streamlit app

st.set_page_config(page_title="ATS Resume Expert")
st.header("ATS Tracking System")
input_text= st.text_area("Job Description: ",key= "input")
uploaded_file = st.file_uploader("Upload Your Resume(PDF)....",type = ["pdf"])

if uploaded_file is not None:
    st.write("PDF uploaded successfully")

submit1 = st.button("Tell me about the resume")
# submit2 = st.button("How can i improve my skills")
submit3 = st.button("Percentage match")


input_prompt1 = """"
You are an experienced HR with tech experience in the field of any one job role from  data science, full stack, 
web development, big data engineering, devops, data analyst, your atsk is to review the provided
resume against the job decsription for these profiles.
please share your professional evaluation on whether the candidates profile aligns with the role.
highlight the strengths and weakness of the applicant in relation to the specified job requirements
"""

input_prompt3 = """"
You are an skilled ATS(APPLICATION TRACKING SYSTEM) scanner with a deep understanding of any one job role  from data science, full stack,  
web development, big data engineering, devops, data analyst, and deep ATS functionality,your task is to evaluate the resume against the provided job description. give me the percentageof match
if the resume matches the job description . first the ouput should come as percentage and then keywords missing and last final thoughts. 
"""

if submit1:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt1,pdf_content,input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt3,pdf_content,input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("Please upload the resume")