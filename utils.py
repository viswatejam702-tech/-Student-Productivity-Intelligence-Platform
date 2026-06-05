import pandas as pd
import joblib

columns = joblib.load("columns.pkl")

PERSONA_IMAGES = {
    "🚀 Deep Focus Achiever":
    "https://images.unsplash.com/photo-1522202176988-66273c2fd55f",

    "📚 Consistent Learner":
    "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40",

    "⚡ Balanced Performer":
    "https://images.unsplash.com/photo-1509062522246-3755977927d7",

    "📱 Distracted Student":
    "https://images.unsplash.com/photo-1516321318423-f06f85e504b3",

    "⚠ Productivity Risk":
    "https://images.unsplash.com/photo-1499750310107-5fef28a66643"
}

def get_persona(score):

    if score >= 85:
        return "🚀 Deep Focus Achiever"

    elif score >= 70:
        return "📚 Consistent Learner"

    elif score >= 55:
        return "⚡ Balanced Performer"

    elif score >= 40:
        return "📱 Distracted Student"

    return "⚠ Productivity Risk"


def get_risk_level(screen, addiction, distraction):

    risk = (
        screen * 5
        + addiction * 25
        + distraction
    )

    if risk < 60:
        return "🟢 Low Risk"

    elif risk < 100:
        return "🟡 Moderate Risk"

    elif risk < 140:
        return "🟠 High Risk"

    else:
        return "🔴 Critical Risk"


def productivity_health(focus, sleep, distraction):

    score = (
        focus * 0.4
        + sleep * 7
        - distraction * 0.2
    )

    score = max(0, min(100, score))

    return round(score, 1)


def ai_coach(data):

    tips = []

    if data["sleep_hours"] < 7:
        tips.append("Increase sleep duration.")

    if data["daily_screen_time"] > 8:
        tips.append("Reduce screen exposure.")

    if data["social_media_hours"] > 4:
        tips.append("Limit social media usage.")

    if data["focus_score"] < 60:
        tips.append("Improve focus sessions.")

    if data["notifications_per_day"] > 100:
        tips.append("Reduce notifications.")

    if len(tips) == 0:
        tips.append(
            "Excellent habits. Continue current routine."
        )

    return tips
