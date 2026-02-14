import streamlit as st
import random

# --- Dictionaries for handwriting traits ---
size_traits = {
    "Large": "Outgoing, Social, Confident",
    "Small": "Detail-oriented, Focused, Reserved",
    "Medium": "Balanced, Practical, Adaptable"
}

slant_traits = {
    "Right": "Emotional, Expressive, Friendly",
    "Left": "Reserved, Introspective, Independent",
    "None": "Logical, Objective, Controlled"
}

pressure_traits = {
    "Heavy": "Determined, Intense, Energetic",
    "Light": "Sensitive, Flexible, Easy-going"
}

# --- Functions ---
def analyze_handwriting(size, slant, pressure):
    return {
        "Size": size_traits[size],
        "Slant": slant_traits[slant],
        "Pressure": pressure_traits[pressure]
    }

def analyze_text_style(text):
    traits = []
    if len(text.split()) > 15:
        traits.append("Expressive, Elaborate")
    else:
        traits.append("Direct, Clear-minded")

    if any(word in text.lower() for word in ["dream", "imagine", "future"]):
        traits.append("Creative, Visionary")
    if any(word in text.lower() for word in ["data", "logic", "reason"]):
        traits.append("Analytical, Rational")
    if "i" == text.lower().split()[0]:
        traits.append("Self-aware, Independent")

    return traits

# --- Streamlit UI ---
st.set_page_config(page_title="Write2Reveal", page_icon="✍️")

st.title("✍️ Write2Reveal: Discover Your Traits")
st.write("Choose **Handwriting Mode** or **Typing Mode** to reveal hidden traits.")

mode = st.radio("Select Mode:", ["Handwriting Input", "Typing Input"])

if mode == "Handwriting Input":
    st.subheader("🖊 Handwriting Analyzer")
    size = st.selectbox("Choose letter size:", ["Large", "Medium", "Small"])
    slant = st.selectbox("Choose slant direction:", ["Right", "Left", "None"])
    pressure = st.selectbox("Choose writing pressure:", ["Heavy", "Light"])
    
    if st.button("Reveal My Traits"):
        result = analyze_handwriting(size, slant, pressure)
        st.success("Your Handwriting Traits:")
        for key, value in result.items():
            st.write(f"**{key}** → {value}")

elif mode == "Typing Input":
    st.subheader("⌨️ Typing Analyzer")
    user_text = st.text_area("Type one or two sentences here:")
    
    if st.button("Reveal My Traits"):
        if user_text.strip():
            result = analyze_text_style(user_text)
            st.success("Your Typing Traits:")
            for trait in result:
                st.write(f"- {trait}")
        else:
            st.warning("Please enter some text!")
