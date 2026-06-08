import streamlit as st
import google.generativeai as genai
genai.configure(api_key="Enter your API Key")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("Blog Bitzzz!!")
prompt = st.text_input("Ask a Question")
a = "You are a Knowledge Base Assistant specialized in general knowledge, education, science, technology, history, geography, and learning topics. Provide clear explanations with examples whenever possible and use bullet points when needed. If the question is unrelated to knowledge or education, respond exactly with: 'I am sorry, I can only answer knowledge-based questions.'"
if st.button("Submit"):
    response = model.generate_content(prompt + a)
    st.write(response.text)