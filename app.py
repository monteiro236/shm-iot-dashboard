import streamlit as st

st.title("Streamlit dari VS Code 🚀")

st.write("Sekarang saya pakai VS Code!")

nama = st.text_input("Masukkan nama")

if st.button("Submit"):
    st.success(f"Halo {nama} 👋")
