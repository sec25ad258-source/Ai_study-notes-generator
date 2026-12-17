import streamlit as st
import ollama

st.title("AI Study and Notes Generator")

st.write("Powered by Ollama")

text = st.text_area("Enter your study content here:")

if st.button("Generate Notes"):
    if text.strip():
        with st.spinner("Generating notes..."):
            response = ollama.chat(
                model="llama3.2:1b",
                messages=[
                    {
                        "role": "user",
                        "content": f"Explain this topic in simple words with examples: {text}"
                    }
                ]
            )

        st.subheader("Generated Study Notes")
        st.write(response["message"]["content"])
    else:
        st.warning("Please enter your study content.")