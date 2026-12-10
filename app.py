from dotenv import load_dotenv
from pathlib import Path
import os
import streamlit as st
from streamlit_option_menu import option_menu
from google import genai

# API
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

# The name of the app
st.header(":red[Igwinya] _Messaging Assistant_ 🤣:rofl:")

# Description
st.subheader("AI Tiktok Assistant", divider="red")

# Message Input box
message = st.text_input("Paste Tiktok message here")


# Handling case sensisivity
message = message.lower()

# add ai prompt: System Prompt
# override message in ai prompt to user dm
with open("ai_v2.txt") as prompt:
    prompt = prompt.read()
message = prompt.replace("message", message)

# Button
button = st.button("Generate Reply")


# generating responses based on possible questions
if button:

    st.balloons()

    st.subheader("Suggested Reply :smiley:", divider="red")
    container = st.container(border=True)

    client = genai.Client(api_key=API_KEY)

    interaction = client.interactions.create(
        model="gemini-3.5-flash",
        input=message

    )
    container.write(interaction.output_text)
# AESTHESTETHICS
st.balloons()

with st.sidebar:
    # sidebar
    selected = option_menu(
        menu_title="Main Menu",
        options=["Reply Tone", "Platform", "Target Audience"],

    )

    st.success("Done")

container = st.container(border=True)
if selected == "Reply Tone":
    container.write("Current Reply Tone:  \n friendly")
if selected == "Platform":
    container.write("Platform:  \n Tiktok")
if selected == "Target Audience":
    container.write("Target Audience:  \n Students")
