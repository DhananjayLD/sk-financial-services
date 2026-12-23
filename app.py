import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from google import genai
from google.genai import types
from datetime import datetime
import os

# ---------------------------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="SK Financial & Insurance Services",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] { display: none; }
    .block-container {
        max-width: 950px;
        padding-top: 1.5rem;
        padding-bottom: 5rem;
    }
    .brand-header {
        text-align: center;
        padding: 1rem 0 1.2rem 0;
        border-bottom: 2px solid #e2e8f0;
        margin-bottom: 1rem;
    }
    .brand-header h1 {
        color: #0f2027;
        font-size: 2.3rem;
        font-weight: 800;
        margin: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# BUSINESS INFORMATION
# ---------------------------------------------------------------------------
BUSINESS = {
    "name": "SK Financial & Insurance Services",
    "founder": "Mr. ShivKailash Shrivas",
    "address": "Infront of SBI Bank, Nari Road, Teka Naka, Nagpur",
    "phones": ["7767866654", "9325299666"],
    "email": "shivkailashshrivas83@gmail.com",
    "services": """
    1. Commercial New Vehicle Loan (NBFC + Non-NBFC Banks)
    2. Commercial Used Vehicle Loan (NBFC + Non-NBFC Banks)
    3. Car Loan (New & Used)
    4. Equipment Loan (Construction, Agricultural, Industrial)
    5. Tractor Loan (New & Used)
    6. General Insurance (Vehicle, Health, Other)
    7. RTO Services (RC Transfer, NOC, Fitness, Permit, Tax Payment)
    """,
}

# ---------------------------------------------------------------------------
# HEADER
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="brand-header">
        <h1>💼 {BUSINESS['name']}</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# GOOGLE SHEET SETUP
# ---------------------------------------------------------------------------
def get_gsheet():
    try:
        creds_dict = st.secrets["gcp_service_account"]
        creds = Credentials.from_service_account_info(
            creds_dict,
            scopes=[
                "https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive"
            ]
        )
        client = gspread.authorize(creds)
        sheet = client.open("SK_Financial_Enquiries").sheet1
        return sheet
    except Exception as e:
        st.warning(f"⚠️ Google Sheet connection failed: {e}")
        return None

# ---------------------------------------------------------------------------
# TABS
# ---------------------------------------------------------------------------
tab1, tab2 = st.tabs(["📝 Loan ya Insurance ke liye Apply kare", "💬 Chat kare"])

# ==================== TAB 1: APPLY FORM ====================
with tab1:
    st.subheader("🚗 वाहन / लोन / इंश्योरेंस आवेदन फॉर्म")
    st.write("कृपया नीचे अपनी जानकारी भरें, हमारी टीम आपसे संपर्क करेगी।")

    with st.form("apply_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("आपका पूरा नाम *")
            mobile = st.text_input("मोबाइल नंबर *")
            city = st.text_input("शहर", value="Nagpur")
        with col2:
            requirement = st.selectbox(
                "आपको क्या चाहिए? *",
                ["Loan Required", "Insurance Required", "Loan + Insurance", "RTO Service"]
            )
            vehicle_name = st.text_input("कौन सी गाड़ी? (Ex: TATA 407, Car, Tractor)")
            mfg_year = st.text_input("Manufacturing Year (Ex: 2020)")

        col3, col4 = st.columns(2)
        with col3:
            loan_amount = st.number_input("अनुमानित लोन राशि (₹)", min_value=0, step=10000, value=0)
        with col4:
            vehicle_type = st.selectbox(
                "वाहन प्रकार",
                ["Commercial New Vehicle", "Commercial Used Vehicle", "Car (New)",
                 "Car (Used)", "Equipment", "Tractor", "Other"]
            )

        message = st.text_area("अतिरिक्त जानकारी (Optional)")

        submitted = st.form_submit_button("✅ Submit Application")

    if submitted:
        if not full_name or not mobile:
            st.error("⚠️ कृपया नाम और मोबाइल नंबर भरें।")
        else:
            row = [
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                full_name,
                mobile,
                city,
                requirement,
                vehicle_name,
                mfg_year,
                loan_amount,
                vehicle_type,
                message,
            ]
            sheet = get_gsheet()
            if sheet:
                try:
                    sheet.append_row(row)
                    st.success("🎉 आपका आवेदन सफलतापूर्वक सबमिट हो गया है! हमारी टीम जल्द संपर्क करेगी।")
                except Exception as e:
                    st.error(f"❌ डेटा सेव करने में समस्या: {e}")
            else:
                st.info("आपका आवेदन रिकॉर्ड हो गया है (Google Sheet सेटअप नहीं है)। कृपया सीधे कॉल करें।")
            st.info(f"📞 संपर्क: {BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}")

# ==================== TAB 2: CHAT (AI) ====================
with tab2:
    st.subheader("💬 AI से चैट करें")

    system_prompt = f"""
    आप {BUSINESS['name']} के एक विनम्र और सहायक डिजिटल असिस्टेंट हैं।
    संस्थापक: {BUSINESS['founder']}
    पता: {BUSINESS['address']}
    फोन: {' / '.join(BUSINESS['phones'])}
    ईमेल: {BUSINESS['email']}

    सेवाएँ:
    {BUSINESS['services']}

    नियम:
    - हमेशा हिंदी में उत्तर दें।
    - संक्षिप्त, सहायक और सटीक उत्तर दें।
    - लोन/EMI के सटीक आंकड़े न दें, कहें "कृपया कॉल करें"।
    - अधिक जानकारी के लिए फोन नंबर और पता दें।
    """

    # 🔑 API Key को Secrets से पढ़ें और साफ करें
    raw_key = st.secrets.get("GEMINI_API_KEY", "")
    api_key = raw_key.strip().replace("\n", "").replace("\r", "")

    if not api_key:
        st.error("⚠️ GEMINI_API_KEY Secrets में सेट नहीं है। कृपया Settings → Secrets में Key डालें।")
        st.stop()

    if not api_key.isascii():
        st.error("⚠️ API Key में गैर-ASCII अक्षर हैं (जैसे चीनी या अदृश्य वर्ण)। कृपया Secrets में Key को फिर से कॉपी-पेस्ट करें।")
        st.stop()

    # नया SDK क्लाइंट
    client = genai.Client(api_key=api_key)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant",
             "content": f"नमस्ते! 🙏 {BUSINESS['name']} में आपका स्वागत है। मैं आपकी क्या मदद कर सकता हूँ?"}
        ]

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("अपना प्रश्न लिखें..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("सोच रहा हूँ..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=[{"role": "user", "parts": [{"text": prompt}]}],
                        config=types.GenerateContentConfig(
                            system_instruction=system_prompt
                        )
                    )
                    reply = response.text
                except Exception as e:
                    reply = f"⚠️ AI उत्तर देने में असमर्थ: {str(e)}\n\nकृपया सीधे कॉल करें: {BUSINESS['phones'][0]}"
            st.markdown(reply)

        st.session_state.chat_history.append({"role": "assistant", "content": reply})

# ---------------------------------------------------------------------------
# OFFICE PHOTO SECTION
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("🏢 हमारा ऑफिस")
if os.path.exists("office.jpg"):
    st.image("office.jpg", caption=f"{BUSINESS['name']} - {BUSINESS['address']}", use_container_width=True)
else:
    st.info("ऑफिस की फोटो के लिए कृपया 'office.jpg' फ़ाइल GitHub पर अपलोड करें।")

# ---------------------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div style="text-align:center; color:#7a8899; font-size:0.85rem; padding:2rem 0 1rem 0; border-top:1px solid #e0e6ef; margin-top:2rem;">
        © {datetime.now().year} {BUSINESS['name']}<br>
        Founder: {BUSINESS['founder']} | 📱 {' / '.join(BUSINESS['phones'])} | ✉️ {BUSINESS['email']}
    </div>
    """,
    unsafe_allow_html=True,
)