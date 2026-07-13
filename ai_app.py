import streamlit as st
from groq import Groq
st.write("Developed by **srsramaj7** with Copilot AI support")
# Load API key from Streamlit secrets
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# List available models
models = client.models.list()
available_models = [m.id for m in models.data]

# Pick the first available model
if available_models:
    selected_model = available_models[0]
else:
    st.error("No models available for your Groq account.")
    st.stop()

st.title("📦 Product Chatbot (Groq-powered)")
st.write(f"Using model: {selected_model}")

user_input = st.text_input("Ask about the product:")

if user_input:
    response = client.chat.completions.create(
        model=selected_model,   # ✅ automatically chosen
        messages=[
            {"role": "system", "content": "You are a helpful product assistant."},
            {"role": "user", "content": user_input}
        ]
    )
    st.write("🤖 Bot:", response.choices[0].message.content)
    # Ownership / Branding
st.sidebar.markdown("### 👑 Ownership")
st.sidebar.write("Developed by **srsramaj7** with Copilot AI support")

