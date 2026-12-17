import streamlit as st
import json

if st.query_params.get("course") == "vot-en":
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
    for lesson_id, lesson in course.items():
        st.header(f"Lesson {lesson_id}: {lesson['title']}")
        text, words, truefalse, grammar, translate = st.tabs([
            "Text", "Words", "True or false?", "Grammar", "Translation"
        ])
        with text:
            st.write(lesson["text"])
