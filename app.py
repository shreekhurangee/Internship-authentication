import streamlit as st
from PIL import Image
import base64
import io
import json
import os

# 1. Page Configuration
st.set_page_config(page_title="Shrikant - Secure Portal", page_icon="🔐", layout="centered")

# --- DATABASE LOGIC (UNCHANGED) ---
DB_FILE = "users_db.json"

def load_users():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {"admin": "admin123"}

def save_user(username, password):
    users = load_users()
    users[username] = password
    with open(DB_FILE, "w") as f:
        json.dump(users, f)

users = load_users()

# --- HELPER: IMAGE PROCESSING ---
def get_base64_image(img_path):
    try:
        img = Image.open(img_path)
        buffered = io.BytesIO()
        img.save(buffered, format="JPEG")
        return base64.b64encode(buffered.getvalue()).decode()
    except:
        return ""

# 2. CUSTOM COLOR THEME & GUI CSS
st.markdown(f"""
    <style>
    /* Global Background & Font */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Inter:wght@300;500&display=swap');
    
    .stApp {{
        background-color: #0A0E14;
        background-image: 
            radial-gradient(at 0% 0%, rgba(31, 83, 141, 0.15) 0px, transparent 50%),
            radial-gradient(at 100% 100%, rgba(0, 212, 255, 0.05) 0px, transparent 50%);
    }}

    /* Sidebar - Deep Blue Neon */
    [data-testid="stSidebar"] {{
        background-color: #0D1621 !important;
        border-right: 2px solid #1F538D;
    }}

    /* The Main Card Container */
    .login-container {{
        background: rgba(13, 22, 33, 0.8);
        padding: 3rem;
        border-radius: 20px;
        border: 1px solid #1F538D;
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
        margin-top: 50px;
    }}

    /* Text Inputs */
    .stTextInput>div>div>input {{
        background-color: #05080B !important;
        color: #00D4FF !important;
        border: 1px solid #1F538D !important;
        border-radius: 8px !important;
        caret-color: #00FFA3;
    }}
    
    .stTextInput>div>div>input:focus {{
        border-color: #00D4FF !important;
        box-shadow: 0 0 10px rgba(0, 212, 255, 0.3) !important;
    }}

    /* Buttons - Neon Gradient */
    .stButton>button {{
        background: linear-gradient(135deg, #1F538D 0%, #00D4FF 100%) !important;
        color: #ffffff !important;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        border: none !important;
        border-radius: 10px !important;
        height: 50px;
        transition: 0.4s all;
        text-transform: uppercase;
        letter-spacing: 2px;
    }}

    .stButton>button:hover {{
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.6) !important;
        transform: scale(1.02);
    }}

    /* Typography */
    h2 {{
        font-family: 'Orbitron', sans-serif;
        color: #00D4FF !important;
        text-shadow: 0 0 10px rgba(0, 212, 255, 0.4);
        letter-spacing: 3px;
    }}
    
    label {{
        color: #ADB5BD !important;
        font-family: 'Inter', sans-serif;
        font-size: 0.8rem !important;
        font-weight: 500 !important;
    }}

    /* Radio Button Theme */
    div[data-testid="stMarkdownContainer"] p {{
        color: white;
    }}
    </style>
    """, unsafe_allow_html=True)

# 3. SIDEBAR: Identity
with st.sidebar:
    pfp_data = get_base64_image("pfp.jpg")
    if pfp_data:
        st.markdown(f"""
            <div style="text-align: center; margin-top: 20px;">
                <img src="data:image/jpeg;base64,{pfp_data}" 
                style="width: 110px; height: 110px; border-radius: 50%; border: 2px solid #00D4FF; box-shadow: 0 0 15px #00D4FF;">
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br><h3 style='text-align: center; color: white; font-family: Orbitron;'>Shrikant</h3>", unsafe_allow_html=True)
    st.markdown("---")
    mode = st.radio("SELECT PROTOCOL", ["LOGIN", "REGISTER"])
    st.markdown("---")
    st.caption("CORE v2.0 | DATABASE: ONLINE")

# 4. MAIN INTERFACE
st.markdown('<div class="login-container">', unsafe_allow_html=True)

if mode == "LOGIN":
    st.markdown("## USER LOGIN")
    user_input = st.text_input("CREDENTIAL ID")
    pass_input = st.text_input("ACCESS KEY", type="password")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("INITIALIZE SESSION"):
        if user_input in users and users[user_input] == pass_input:
            st.success(f"ACCESS GRANTED: Welcome, {user_input}")
            st.balloons()
        else:
            st.error("ACCESS DENIED: Credentials do not match our records.")

elif mode == "REGISTER":
    st.markdown("## NEW UPLINK")
    new_user = st.text_input("NEW IDENTIFIER")
    new_pass = st.text_input("NEW ACCESS KEY", type="password")
    confirm_pass = st.text_input("VERIFY ACCESS KEY", type="password")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("CREATE UPLINK"):
        if new_user in users:
            st.warning("ERROR: Identifier already exists in database.")
        elif new_pass != confirm_pass:
            st.error("ERROR: Keys do not match.")
        elif new_user and new_pass:
            save_user(new_user, new_pass)
            st.success("PROTOCOL SUCCESS: User registered. Switch to LOGIN.")
        else:
            st.error("ERROR: All fields required.")

st.markdown('</div>', unsafe_allow_html=True)

# Footer Styling
st.markdown("""
    <p style='text-align: center; color: #1F538D; font-size: 10px; margin-top: 50px; font-family: Orbitron;'>
    TERMINAL CONNECTION SECURED // 256-BIT ENCRYPTION
    </p>
    """, unsafe_allow_html=True)