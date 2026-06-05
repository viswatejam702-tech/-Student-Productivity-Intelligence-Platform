import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Student Productivity Intelligence Platform",
    page_icon="🎓",
    layout="wide"
)

# ==================================================
# LOAD DATA
# ==================================================

DATA_PATH = r"C:\ds and AI\ALL DATASETS\student_phone_addiction_affects_on_productivity(in).csv"

try:
    df = pd.read_csv(DATA_PATH)
except Exception as e:
    st.error(f"Dataset Error: {e}")
    st.stop()

# ==================================================
# LOAD MODEL
# ==================================================

try:
    model = joblib.load("rf_model.pkl")
except:
    st.error(
        "rf_model.pkl not found. Run train_model.py first."
    )
    st.stop()

# ==================================================
# FUNCTIONS
# ==================================================

def get_persona(score):

    if score >= 85:
        return "🚀 Deep Focus Achiever"

    elif score >= 70:
        return "📚 Consistent Learner"

    elif score >= 55:
        return "⚡ Balanced Performer"

    elif score >= 40:
        return "📱 Distracted Student"

    else:
        return "⚠ Productivity Risk"


def productivity_health(
    focus_score,
    sleep_hours,
    distraction_score
):

    score = (
        focus_score * 0.4
        + sleep_hours * 7
        - distraction_score * 0.2
    )

    score = max(0, min(100, score))

    return round(score, 1)


def get_risk_level(
    screen_time,
    addiction_level,
    distraction_score
):

    risk = (
        screen_time * 5
        + addiction_level * 25
        + distraction_score
    )

    if risk < 60:
        return "🟢 Low Risk"

    elif risk < 100:
        return "🟡 Moderate Risk"

    elif risk < 140:
        return "🟠 High Risk"

    else:
        return "🔴 Critical Risk"


def ai_coach(data):

    tips = []

    if data["sleep_hours"] < 7:
        tips.append("😴 Increase sleep duration")

    if data["daily_screen_time"] > 8:
        tips.append("📵 Reduce screen time")

    if data["social_media_hours"] > 4:
        tips.append("📱 Limit social media usage")

    if data["focus_score"] < 60:
        tips.append("🎯 Improve focus sessions")

    if data["notifications_per_day"] > 100:
        tips.append("🔕 Reduce notifications")

    if len(tips) == 0:
        tips.append(
            "✅ Excellent habits. Continue current routine."
        )

    return tips

# ==================================================
# SIDEBAR
# ==================================================

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Prediction Center",
        "Feature Importance",
        "Correlation Explorer",
        "AI Coach"
    ]
)

# ==================================================
# DASHBOARD
# ==================================================

if menu == "Dashboard":

    st.title("🎓 Student Productivity Intelligence Platform")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Students",
        len(df)
    )

    c2.metric(
        "Avg Productivity",
        round(df["productivity_score"].mean(), 2)
    )

    c3.metric(
        "Avg Focus Score",
        round(df["focus_score"].mean(), 2)
    )

    c4.metric(
        "Avg Sleep Hours",
        round(df["sleep_hours"].mean(), 2)
    )

    fig = px.histogram(
        df,
        x="productivity_score",
        title="Productivity Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# PREDICTION CENTER
# ==================================================

elif menu == "Prediction Center":

    st.title("🎯 Productivity Prediction")

    age = st.slider("Age", 15, 40, 20)

    daily_screen_time = st.slider(
        "Daily Screen Time",
        0.0,
        15.0,
        5.0
    )

    social_media_hours = st.slider(
        "Social Media Hours",
        0.0,
        10.0,
        3.0
    )

    study_hours = st.slider(
        "Study Hours",
        0.0,
        12.0,
        4.0
    )

    sleep_hours = st.slider(
        "Sleep Hours",
        3.0,
        12.0,
        7.0
    )

    notifications_per_day = st.slider(
        "Notifications",
        0,
        300,
        80
    )

    focus_score = st.slider(
        "Focus Score",
        0,
        100,
        70
    )

    coffee_per_day = st.slider(
        "Coffee Per Day",
        0,
        10,
        2
    )

    breaks_per_day = st.slider(
        "Breaks Per Day",
        0,
        20,
        5
    )

    night_usage = st.slider(
        "Night Usage",
        0,
        10,
        2
    )

    distraction_score = st.slider(
        "Distraction Score",
        0,
        100,
        40
    )

    addiction_text = st.selectbox(
        "Addiction Level",
        ["Low", "Medium", "High"]
    )

    addiction_map = {
        "Low": 0,
        "Medium": 1,
        "High": 2
    }

    addiction_level = addiction_map[addiction_text]

    if st.button("Predict"):

        sample = pd.DataFrame([{
            "age": age,
            "daily_screen_time": daily_screen_time,
            "social_media_hours": social_media_hours,
            "study_hours": study_hours,
            "sleep_hours": sleep_hours,
            "notifications_per_day": notifications_per_day,
            "focus_score": focus_score,
            "coffee_per_day": coffee_per_day,
            "breaks_per_day": breaks_per_day,
            "night_usage": night_usage,
            "distraction_score": distraction_score,
            "addiction_level": addiction_level
        }])

        prediction = model.predict(sample)[0]

        persona = get_persona(prediction)

        health = productivity_health(
            focus_score,
            sleep_hours,
            distraction_score
        )

        risk = get_risk_level(
            daily_screen_time,
            addiction_level,
            distraction_score
        )

        st.success(
            f"Predicted Productivity Score: {prediction:.2f}"
        )

        st.info(persona)

        st.metric(
            "Health Score",
            health
        )

        st.warning(risk)

# ==================================================
# FEATURE IMPORTANCE
# ==================================================

elif menu == "Feature Importance":

    st.title("📊 Feature Importance")

    try:

        columns = joblib.load("columns.pkl")

        importance_df = pd.DataFrame({
            "Feature": columns,
            "Importance": model.feature_importances_
        })

        importance_df = importance_df.sort_values(
            "Importance",
            ascending=False
        )

        fig = px.bar(
            importance_df,
            x="Importance",
            y="Feature",
            orientation="h"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except Exception as e:

        st.error(e)

# ==================================================
# CORRELATION
# ==================================================

elif menu == "Correlation Explorer":

    st.title("📈 Correlation Explorer")

    corr = df.corr(
        numeric_only=True
    )

    fig = px.imshow(
        corr,
        text_auto=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# AI COACH
# ==================================================

elif menu == "AI Coach":

    st.title("🤖 AI Productivity Coach")

    data = {

        "sleep_hours":
        st.slider(
            "Sleep",
            3,
            12,
            7
        ),

        "daily_screen_time":
        st.slider(
            "Screen Time",
            0,
            15,
            5
        ),

        "social_media_hours":
        st.slider(
            "Social Media",
            0,
            10,
            3
        ),

        "focus_score":
        st.slider(
            "Focus",
            0,
            100,
            70
        ),

        "notifications_per_day":
        st.slider(
            "Notifications",
            0,
            300,
            80
        )
    }

    tips = ai_coach(data)

    for tip in tips:
        st.info(tip)