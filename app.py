
from dotenv import load_dotenv
from pathlib import Path
import os
import streamlit as st
from streamlit_option_menu import option_menu
from google import genai

# API CONFIGURATION
BASE_DIR = Path(__file__).resolve().parent

# Load local .env file (for VS Code)
load_dotenv(BASE_DIR / ".env")

# Get API key from Streamlit Cloud Secrets or local .env
API_KEY = st.secrets.get(
    "GEMINI_API_KEY",
    os.getenv("GEMINI_API_KEY")
)

# The name of the app
st.header(":red[Igwinya] _Messaging Assistant_ 🤣:rofl:")

# Description
st.subheader("AI TikTok Assistant", divider="red")

# Message Input box
message = st.text_input("Paste TikTok message here")

# Handling case sensitivity
message = message.lower()

# Load AI prompt
with open(BASE_DIR / "ai_v2.txt", encoding="utf-8") as prompt_file:
    prompt = prompt_file.read()

# Add AI prompt
message = prompt.replace("message", message)

# Button
button = st.button("Generate Reply")

# Generate responses
if button:
    if not API_KEY:
        st.error("API key not found. Please configure GEMINI_API_KEY.")
    elif not message.strip():
        st.warning("Please paste a TikTok message first.")
    else:
        st.balloons()

        st.subheader("Suggested Reply :smiley:", divider="red")
        container = st.container(border=True)

        client = genai.Client(api_key=API_KEY)

        interaction = client.interactions.create(
            model="gemini-3.5-flash",
            input=message
        )

        container.write(interaction.output_text)

# AESTHETICS
st.balloons()

with st.sidebar:
    selected = option_menu(
        menu_title="Main Menu",
        options=["Reply Tone", "Platform", "Target Audience"],
    )

    st.success("Done")

container = st.container(border=True)

if selected == "Reply Tone":
    container.write("Current Reply Tone:  \n friendly")

elif selected == "Platform":
    container.write("Platform:  \n TikTok")

elif selected == "Target Audience":
    container.write("Target Audience:  \n Students")



   
      
