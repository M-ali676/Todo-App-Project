import streamlit as st
import requests
import time

API_URL = "http://127.0.1:8000/api/"

st.set_page_config(
    page_title="Task Todo App",
    page_icon="📝",
    layout="wide",
)

st.title("📝 M.Ali Todo App")

with st.sidebar:
    st.header("Add New Task") 
    new_task=st.text_input("Task Title", placeholder="Enter task title here...")
    col1, col2=st.columns(2)
    with col1:
        add_button=st.button("Add Task", use_container_width=True)
    with col2:
        refresh_button=st.button("Refresh", use_container_width=True)

if add_button and new_task:
    response=requests.post(
        f"{API_URL}todos/create/",
        json={"title": new_task}
    )

    if response.status_code == 200:
        st.success(f"Task added successfully: {new_task}")
        time.sleep(1)
        st.radio()
    else:
        st.error("Failed to add task. Please try again.")
# main content area
col1, col2 = st.columns(3,1)
with col1:
    st.subheader("Your Tasks")
    # fetching todos from the API
    try:
        response = requests.get(f"{API_URL}todos/")
        if response.status_code == 200:
            data = response.json()
            todos = data.get("todos", [])

            if not todos:
                st.info("No tasks found. Please add a task!")
        else:
            for todo in todos:
                with st.container():
                    col_check, col_title, col_delete = st.columns([0.5,4,2,1])
                    with col_check:
                        completed = st.checkbox("", value = todo["completed"], key=f"checkbox_{todo['id']}")
                    with col_title:
                        st.write(todo["title"])
                    with col_delete:
                        delete_button = st.button("Delete", key=f"delete_{todo['id']}")
                        if delete_button:
                            del_response = requests.delete(f"{API_URL}todos/delete/{todo['id']}/")
                            if del_response.status_code == 200:
                                st.success("Task deleted successfully!")
                                time.sleep(1)
                                st.radio()
                            else:
                                st.error("Failed to delete task. Please try again.")  

with col2:
    st.subheader("Statistics of all Tasks!")
