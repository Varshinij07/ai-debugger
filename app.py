import streamlit as st
from debugger import debug_code

st.set_page_config(page_title="AI Debugging Assistant")

st.title("🧠 AI Debugging Assistant")

# Language selection
language = st.selectbox("Select Language", ["Python", "C++", "Java"])

# Code input
code = st.text_area("Paste your code here", height=300)

# Debug button
if st.button("Debug Code"):
    if code.strip() == "":
        st.warning("Please enter code first")
    else:
        with st.spinner("Analyzing your code..."):
            result = debug_code(code, language)
            st.success("Done!")
            st.code(result)