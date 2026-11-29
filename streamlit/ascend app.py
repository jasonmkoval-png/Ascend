import streamlit as st
import json

from datetime import date, timedelta

with open("city_data.json", "r") as file:
    city_data = json.load(file)

total_hours = city_data["total_hours"]
today = date.today()

study_dates = set()

for session in city_data.get("sessions", []):
    if session["hours"] > 0:
        study_dates.add(date.fromisoformat(session["date"]))

st.write(f"Days Studied: {len(study_dates)}")
streak = 0
check_date = today

if today not in study_dates:
    check_date = today - timedelta(days=1)

while check_date in study_dates:
    streak += 1
    check_date -= timedelta(days=1)

daily_hours = 0
weekly_hours = 0

st.title("ASCEND")
st.write("Turn ambition into achievement")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Today", f"{daily_hours:.1f} hrs")

with col2:
    st.metric("This week", f"{weekly_hours:.1f} hrs")

with col3:
    st.metric("Lifetime", f"{total_hours:.1f} hrs")

with col4:
    st.metric("Study Streak", f"{streak} days")

# st.write(f"Current Study Streak: {streak} days")


for session in city_data.get("sessions", []):
    if session["date"] == today.isoformat():
        daily_hours += session["hours"]

start_of_week = today - timedelta(days=today.weekday())


for session in city_data.get("sessions", []):
    session_date = date.fromisoformat(session["date"])

    if start_of_week <= session_date <= today:
        weekly_hours += session["hours"]

# st.write(f"Hours Studied This Week: {weekly_hours:.1f}")
# st.write(f"Hours Studied Today: {daily_hours:.1f}")

# st.metric(
    # label="Lifetime Study Hours",
    # value=f"{total_hours:.1f} hrs")


def calculate_progress(hours_completed, weekly_goal):
    percentage = (hours_completed / weekly_goal) * 100
    return percentage


weekly_goal = st.slider(
    "Enter your weekly goal (hours):",
    min_value=1,
    max_value=168,
    value=30
)

hours_completed = weekly_hours

goal_percentage = calculate_progress(hours_completed, weekly_goal)
st.write(f"Goal Completion: {goal_percentage:.0f}%")

st.progress(min(goal_percentage / 100, 1.0))

if goal_percentage >= 100:
    st.success("Weekly goal achieved!")
else:
    st.warning("Keep pushing! You haven't reached your goal yet.")

if False:
    # st.header("Daily Productivity Tracker")
    """
    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    daily_hours = []

    for day in days:
        hours = st.number_input(
            f"Hours worked on {day}:",
            min_value=0,
            value=0

        )

        daily_hours.append(hours)


    weekly_total = sum(daily_hours)
    """

if total_hours >= 30:
    city_level = 3
elif total_hours >= 10:
    city_level = 2
else:
    city_level = 1

st.write(f"City Level: {city_level}")
st.header("Your City")

if city_level == 1:
    city = [
        "🌱 🌱 🌱 🌱 🌱",
        "🌱 🌱 🏠 🌱 🌱",
        "🌱 🌱 🟫 🌱 🌱",
        "🌱 🌱 🟫 🌱 🌱",
        "🌱 🌱 🌱 🌱 🌱"
    ]

elif city_level == 2:
    city = [
        "🌳 🌱 🏠 🌱 🌳",
        "🌱 🏠 🛣️ 🏠 🌱",
        "🌱 🏪 🛣️ 🏠 🌱",
        "🌱 🌱 🛣️ 🌱 🌱",
        "🌳 🌱 🏠 🌱 🌳"
    ]

else:
    city = [
        "🌳 🏢 🏙️ 🏢 🌳",
        "🏠 🏬 🛣️ 🏢 🏠",
        "🏢 🏢 🛣️ 🏬 🏢",
        "🌳 🏠 🛣️ 🏢 🌳",
        "🏠 🏢 🏙️ 🏢 🏠"
    ]

for row in city:
    st.write(row)
# st.write(f"Total Hours This Week: {weekly_total}")
if "save_message" in st.session_state:
    st.success(st.session_state.pop("save_message"))


def reset_session_input():
    st.session_state["session_hours"] = 0.0


st.header("Log a Study Session")

if "session_hours" not in st.session_state:
    st.session_state["session_hours"] = 0.0

session_hours = st.number_input(
    "How many hours did you study?",
    min_value=0.0,
    step=0.5,
    key="session_hours"
)


def save_study_session():
    hours = st.session_state["session_hours"]

    if hours > 0:
        city_data["total_hours"] += hours

        if "sessions" not in city_data:
            city_data["sessions"] = []

        city_data["sessions"].append({
            "date": date.today().isoformat(),
            "hours": hours
        })

        with open("city_data.json", "w") as file:
            json.dump(city_data, file, indent=4)

        st.session_state["session_hours"] = 0.0
        st.session_state["save_message"] = (
            f"Saved {hours:.1f} hours!"
        )
    else:
        st.session_state["save_message"] = (
            "Enter more than 0 hours"
        )


st.button("Save Study Session", on_click=save_study_session)

st.header("Study Session History")

for session in reversed(city_data.get("sessions", [])):
    st.write(f"{session['date']} - {session['hours']:.1f} hours")
