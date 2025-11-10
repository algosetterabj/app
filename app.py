import streamlit as st

st.set_page_config(page_title="Daily Wellness Check-in", layout="centered")

st.title("🧘‍♂️ Daily Wellness Check-in")
st.caption("A Prototype for Early Mental Health Monitoring")

st.write("### How was your day?")

# 1. Time spent indoors
indoors = st.selectbox(
    "1. How many hours did you spend indoors today?",
    ["< 4 hours (Low Risk)", "4–8 hours (Moderate Risk)", "8+ hours (Higher Risk)"]
)

# 2. Mood swings
mood = st.radio(
    "2. How would you rate your Mood Swings today?",
    ["Low (Stable, generally calm)", "Medium (A few emotional ups/downs)", "High (Significant, disruptive emotional changes)"]
)

# 3. Stress level
stress = st.radio(
    "3. How much stress did you feel today?",
    ["Low/None", "Moderate/Manageable", "High/Overwhelming"]
)

# 4. Anxiety
anxiety = st.radio(
    "4. Did you feel significant anxiety or panic today?",
    ["No", "Yes, it was noticeable"]
)

# 5. Positive activities
activities = st.selectbox(
    "5. How many positive activities did you complete (work/social/exercise)?",
    ["None (Higher Risk)", "1–2 (Moderate)", "3+ (Healthy)"]
)

# Analyze button
if st.button("🔍 Analyze My Day", use_container_width=True):
    score = 0

    # Simple scoring logic
    if "8+" in indoors: score += 2
    elif "4–8" in indoors: score += 1

    if "Medium" in mood: score += 1
    elif "High" in mood: score += 2

    if "Moderate" in stress: score += 1
    elif "High" in stress: score += 2

    if anxiety == "Yes, it was noticeable": score += 2

    if "None" in activities: score += 2
    elif "1–2" in activities: score += 1

    # Interpretation
    if score <= 3:
        result = "🌿 You seem to be doing well! Maintain your balance and keep up the positive habits."
        color = "green"
    elif 4 <= score <= 6:
        result = "🌤️ Your day seems moderately stressful. Try unwinding with relaxing activities or light exercise."
        color = "orange"
    else:
        result = "⚠️ You might be under high stress or low engagement. Take time for self-care and talk to someone if needed."
        color = "red"

    st.markdown(f"### **Today's Analysis:**")
    st.markdown(f"<p style='color:{color}; font-size:18px;'>{result}</p>", unsafe_allow_html=True)

    st.markdown("---")
    st.caption("This tool provides general insights and is not a substitute for professional advice.")


