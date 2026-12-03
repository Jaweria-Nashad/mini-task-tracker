import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"
st.set_page_config(page_title="Task Tracker", page_icon="✅")
st.title("✅ Task Tracker")
st.caption("Create, view and update your tasks.")

with st.form("create_form", clear_on_submit=True):
    st.subheader("Create a task")
    title = st.text_input("Title")
    description = st.text_area("Description")
    priority = st.selectbox("Priority", ["low", "medium", "high"], index=1)
    submitted = st.form_submit_button("Create task")
    if submitted:
        try:
            response = requests.post(
                f"{API_URL}/tasks",
                json={"title": title, "description": description, "priority": priority},
                timeout=5
            )
            if response.status_code == 201:
                st.success("Task created.")
            else:
                st.error(response.json().get("detail", "Could not create task."))
        except requests.RequestException:
            st.error("Cannot connect to API. Start FastAPI first.")

st.divider()
st.subheader("Your tasks")
status_filter = st.selectbox("Status filter", ["all", "open", "in_progress", "done"])
priority_filter = st.selectbox("Priority filter", ["all", "low", "medium", "high"])
params = {}
if status_filter != "all":
    params["status"] = status_filter
if priority_filter != "all":
    params["priority"] = priority_filter

try:
    response = requests.get(f"{API_URL}/tasks", params=params, timeout=5)
    response.raise_for_status()
    for task in response.json():
        with st.expander(f"#{task['id']} — {task['title']} ({task['status']})"):
            st.write(task["description"] or "No description")
            st.write(f"Priority: {task['priority']}")
            st.caption(f"Created: {task['created_at']} | Updated: {task['updated_at']}")
            with st.form(f"edit_{task['id']}"):
                new_title = st.text_input("Title", value=task["title"])
                new_description = st.text_area("Description", value=task["description"])
                new_priority = st.selectbox(
                    "Priority", ["low", "medium", "high"],
                    index=["low", "medium", "high"].index(task["priority"])
                )
                new_status = st.selectbox(
                    "Status", ["open", "in_progress", "done"],
                    index=["open", "in_progress", "done"].index(task["status"])
                )
                if st.form_submit_button("Save changes"):
                    result = requests.patch(
                        f"{API_URL}/tasks/{task['id']}",
                        json={"title": new_title, "description": new_description,
                              "priority": new_priority, "status": new_status},
                        timeout=5
                    )
                    if result.ok:
                        st.success("Task updated. Refresh to see the latest values.")
                    else:
                        st.error(result.json().get("detail", "Update failed."))
except requests.RequestException:
    st.error("Could not load tasks. Make sure FastAPI is running.")
