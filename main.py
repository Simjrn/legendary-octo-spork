import streamlit as st
import json

if st.query_params.get("course") == "vot-en" and "lesson" in st.query_params:
    lesson = st.query_params.get("lesson")
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
        for lesson_id, lesson in course.items():
            st.header(f"lesson {lesson_id}: {lesson['title']}")
            q_counter = 0
            for q, q_contents in lesson.items():
                st.write(f"{q} - {q_contents}")
                q_counter = q_counter + 1
            num_tabs = 4  # Can be any integer variable
            tab_titles = [f"{i + 1}" for i in range(num_tabs)]
            tabs = st.tabs(tab_titles)

# Loop through each tab container
for i, tab in enumerate(tabs):
    with tab:
        st.write(f"Content for Lesson {i + 1}")




elif st.query_params.get("course") == "vot-en":
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
    for lesson_id, lesson in course.items():
        st.button(f"Lesson {lesson_id}: {lesson['title']}", width="stretch")
