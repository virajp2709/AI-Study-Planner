import streamlit as st
from datetime import date
import matplotlib.pyplot as plt

st.title("🎓 AI Study Planner")

exam_date = st.date_input("Exam Date")

subjects = st.text_area(
    "Enter Subjects (one per line)"
)

hours = st.number_input(
    "Hours Available Per Day",
    min_value=1,
    max_value=15
)

if st.button("Generate Study Plan"):

    subjects_list = [s for s in subjects.split("\n") if s.strip()]

    days_left = (exam_date - date.today()).days

    st.success("Plan Generated")

    st.subheader("📅 Exam Countdown")
    st.write(f"Days Remaining: {days_left}")

    st.subheader("📚 Study Schedule")

    if len(subjects_list) > 0:
        study_hours = hours / len(subjects_list)

        for subject in subjects_list:
            st.write(
               f"✅ Study {subject} - {study_hours:.1f} hours/day"
            )
        labels = subjects_list
        sizes = [study_hours] * len(subjects_list)

        fig, ax = plt.subplots()

        ax.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%"
        )

    st.pyplot(fig)
    st.subheader("📅 Daily Timetable")
    start_hour = 9

    for subject in subjects_list:
        end_hour = start_hour + int(study_hours)

        st.write(
            f"🕒 {subject}: {start_hour}:00 - {end_hour}:00"
        )

        start_hour = end_hour + 1

priority = st.selectbox(
    "Priority",
    ["High", "Medium", "Low"]
    )
if priority == "High":
    st.error("🔥 High Priority")

elif priority == "Medium":
    st.warning("⚡ Medium Priority")

else:
    st.success("✅ Low Priority")
    st.subheader("📈 Study Progress")

progress = st.slider(
    "Progress %",
    0,
    100,
    0
)

st.progress(progress)
st.subheader("📊 Subject Distribution")
if progress < 30:
    st.error("😴 You need to study more!")
elif progress < 70:
    st.warning("💪 Good progress, keep going!")
else:
    st.success("🚀 Excellent! You're exam ready!")

