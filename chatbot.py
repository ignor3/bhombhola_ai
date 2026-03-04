import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Bhombhola AI", page_icon="🤖")
st.title("🤖 BHOMBHOLA AI")

# API KEY
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"] 
genai.configure(api_key=GOOGLE_API_KEY)

@st.cache_resource
def load_any_working_model():
    # Computer-ke bolchi: "Bhai, jeita kaj kore oitai load koro!"
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    
    # Priority List: 1.5-flash -> 1.5-flash-8b -> pro -> first one found
    if 'models/gemini-1.5-flash' in available_models:
        m_name = 'models/gemini-1.5-flash'
    elif 'models/gemini-1.5-flash-8b' in available_models:
        m_name = 'models/gemini-1.5-flash-8b'
    else:
        m_name = available_models[0] # Jeta pabe oitai nibe
        
    return genai.GenerativeModel(model_name=m_name)

try:
    model = load_any_working_model()
except Exception as e:
    st.error(f"No models are working: {e}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What do you want to know?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = model.generate_content(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Error: {e}")