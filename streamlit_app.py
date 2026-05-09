import streamlit as st
import requests

st.set_page_config(
    page_title="AI Engineering Workflow Assistant",
    layout="wide"
)

st.title("AI Engineering Workflow Assistant")

requirement = st.text_area(
    "Enter Software Requirements"
)

if st.button("Run Workflow"):

    try:

        response = requests.post(
            "http://127.0.0.1:8000/run-workflow",
            json={
                "requirement": requirement
            }
        )

        st.write("Status Code:", response.status_code)

        if response.status_code != 200:
            st.error("Backend Error")
            st.text(response.text)

        else:

            data = response.json()

            st.subheader("Engineering Plan")
            st.json(data.get("plan"))

            st.subheader("Generated Files")
            st.json(data.get("generated_files"))

            st.subheader("Runtime Logs")
            st.json(data.get("execution_logs"))

            st.subheader("Debugging Activity")
            st.json(data.get("debug_logs"))

            st.subheader("Validation Report")
            st.json(data.get("validation_report"))

    except Exception as e:
        st.error(str(e))