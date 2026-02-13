import time

import streamlit as st
from knowledge_base import KnowledgeBaseService


if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

st.title("database update service")
uploader_file = st.file_uploader(
    "please upload txt file",
    type=['txt'],
    accept_multiple_files=False,
)

if uploader_file is not None:
    file_name = uploader_file.name
    file_size = uploader_file.size / 1024

    st.subheader(f"File Name: {file_name}")
    st.write(f"size: {file_size}")

    # get_values to get the content of the uploaded file
    text = uploader_file.getvalue().decode("utf-8")
    with st.spinner("Loading file..."):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)
