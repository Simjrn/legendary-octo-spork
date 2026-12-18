import streamlit as st
import json
from streamlit_sortables import sort_items


def render_question(question, content):
    st.write(question)
    if question == 'text' or question == 'notes':
        st.markdown(content)
    elif question == "words":
        col1, col2 = st.columns(2)
        col1 = col1.container(border=True)
        col2 = col2.container(border=True)
        for left, right in content.items():   
            with col1:
                st.write(left)
                st.divider()
            with col2:
                st.write(right)
                st.divider()
    elif question == "match":
        original_items = []
        options = []
        for ans, q in content.items():
            options.append(ans)
            original_items.append({'header' : q, 'items' : []})
        original_items.append({'header' : 'Options', 'items' : options})
        sorted_items = sort_items(original_items, multi_containers=True)
        st.write(sorted_items)
        counter = 0
        for item in sorted_items:
            if st.button("Submit", key="submit"):
                if item['items'][0] == content[counter]:
                    st.success("Correct!")
    else:
        st.write(content)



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
            num_tabs = q_counter - 1
            tab_titles = [f"{i + 1}" for i in range(num_tabs)]
            tabs = st.tabs(tab_titles)
            q_counter = 0
            for q, q_contents in lesson.items():
                if q == 'title':
                    pass
                else:
                    with tabs[q_counter]:
                        render_question(q, q_contents)
                        q_counter = q_counter + 1
elif st.query_params.get("course") == "vot-en":
    with open("Vot-en/course.json", encoding="utf-8") as f:
        course = json.load(f)
    for lesson_id, lesson in course.items():
        st.markdown(
        f'<a href="/?course=vot-en&lesson={lesson_id}" target="_self">Lesson {lesson_id}: {lesson['title']}</a>',
        unsafe_allow_html=True,
        )

else:
    st.header("Welcome to Learn Votic!")
    course = st.selectbox("Choose a course:", ["Votic from English"])
    courses = {"Votic from English":"vot-en"}
    course = courses[course]
    st.markdown(
    f'<a href="/?course={course}" target="_self">Start learning!</a>',
    unsafe_allow_html=True,
    )

