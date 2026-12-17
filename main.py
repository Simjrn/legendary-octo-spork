import streamlit as st
import json

if st.query_params.get("course") == "vot-en" and "lesson" in st.query_params:
    lesson = st.query_params.get("lesson")
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
        for lesson_id, lesson in course.items():
            st.header(f"lesson {lesson_id}: {lesson['title']}")
            for q, q_contents in lesson.items():
                st.write(f"{q} - {q_contents}")
elif st.query_params.get("course") == "vot-en":
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
    for lesson_id, lesson in course.items():
        st.button(f"Lesson {lesson_id}: {lesson['title']}", width="stretch")
