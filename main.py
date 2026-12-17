import streamlit as st

if "word" in st.query_params:
  st.write(st.query_params["word"])
