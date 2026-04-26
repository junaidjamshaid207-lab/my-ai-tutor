import streamlit as st
from groq import Groq

# Aap ki Key
apki_key = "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"
client = Groq(api_key=apki_key)

st.set_page_config(page_title="AI Coding Tutor", page_icon="💻")
st.title("🚀 Universal AI Coding Tutor")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Aaj kya seekhna hai?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a professional Coding Tutor. Explain in simple Roman Urdu."},
                {"role": "user", "content": prompt}
            ]
        )
        full_response = response.choices[0].message.content
        st.markdown(full_response)
    st.session_state.messages.append({"role": "assistant", "content": full_response})
