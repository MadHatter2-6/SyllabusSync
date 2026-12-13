import streamlit as st
import pandas as pd
from ics import Calendar, Event
st.set_page_config(page_title="SyllabusSync AI", page_icon="🎓", layout="wide")
st.title("🎓 SyllabusSync AI: Semester Time Manager")
st.subheader(
    "Upload your Plan of Instruction ➡️ Auto-Build Calendar & VS Code Journal")

with st.sidebar:
    st.header("⚙️ Course Settings")
    course_code = st.selectbox("Select Course", [
        "CPT-123 (Intro to AI)",
        "CPT-127 (Python I)",
        "CYB-282 (Security & Risk)"
    ])
    reminder_days = st.slider("Remind me how many days before?", 1, 7, 2)
    uploaded_file = st.file_uploader(
        "Upload Plan of Instruction (PDF/TXT)", type=["pdf", "txt"])
st.write("### 📋 Extracted Assignments Preview")
st.info("💡 You can double-click any cell in the table below to edit dates or assignment names!")

sample_data = pd.DataFrame([
    {"Course": "CPT-127", "Assignment": "Lab 1: Variables & Input",
        "Due Date": "2027-09-15", "Type": "Lab"},
    {"Course": "CPT-123", "Assignment": "Discussion: What is AI?",
        "Due Date": "2027-01-18", "Type": "Discussion"},
    {"Course": "CYB-282", "Assignment": "Quiz 1: Risk Frameworks",
        "Due Date": "2027-01-20", "Type": "Quiz"},
])
edited_df = st.data_editor(
    sample_data, num_rows="dynamic", use_container_width=True)
col1, col2 = st.columns(2)

with col1:
    st.write("### 📅 1. Export to Google Calender")
    if st.button("generate Google Calender File (.ics)"):
        cal = Calendar()
        for index, row in edited_df.iterrows():
            event = Event()
            event.name = f"{row['Course']}: {row['Assignment']}"
            event.begin = row['Due Date']
            event.description = f"Type: {row['Type']}"
            cal.events.add(event)
        with open("syllabus_events.ics", "w") as f:
            f.writelines(cal)
        st.success("✅ Google Calendar file generated! Download it below.")
        st.download_button(
            label="⬇️ Download .ics File",
            data=open("syllabus_events.ics", "rb").read(),
            file_name="syllabus_events.ics",
            mime="text/calendar"
        )
        with col2:
            st.write("### 📝 2. Export to VS Code Markdown Checkboxes")
            markdown_output = ""
            for index, row in edited_df.iterrows():
                markdown_output += f"- [ ] **{row['Course']}**: {row['Assignment']} (Due: {row['Due Date']})\n"
                st.code(markdown_output, language="markdown")
