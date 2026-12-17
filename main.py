import streamlit as st
import json

if "course" in st.query_params:
  if st.query_params["course"] == "vot-en":
    with open("Vot-en/course.json", encoding="utf-8") as course:
      course = course.read()
      course = json.loads(course)
      st.write(course)
      for item in course:
        for lesson in item:
          st.write(lesson)
          text, words, truefalse, grammar, translate = st.tabs(["Text", "Words", "True or false?", "Grammar", "Translation"])
          with text:
            st.write(lesson["text"])
