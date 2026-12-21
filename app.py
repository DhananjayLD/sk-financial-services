import streamlit as st
import time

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
    /* Hide sidebar */
    [data-testid="stSidebar"] { display: none; }
    
    /* Center main content */
    .block-container {
        max-width: 850px;
        padding-top: 1.5rem;
        padding-bottom: 5rem;
    }
    
    /* Header */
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
        letter-spacing: 0.5px;
    }
    
    /* Chat message */
    .stChatMessage {
        border-radius: 12px;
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
}

SERVICES_HINDI = """
हमारी सेवाएँ:
1. Commercial New Vehicle Loan (NBFC + Non-NBFC Banks)
2. Commercial Used Vehicle Loan (NBFC + Non-NBFC Banks)
3. Car Loan (New & Used)
4. Equipment Loan (Construction, Agricultural, Industrial)
5. Tractor Loan (New & Used)
6. General Insurance (Vehicle, Health, Other)
7. RTO Services (RC Transfer, NOC, Fitness, Permit, Tax Payment)
"""

# ---------------------------------------------------------------------------
# AI CHATBOT LOGIC (HINDI)
# ---------------------------------------------------------------------------
def get_bot_response(user_query):
    q = user_query.lower()
    
    if any(word in q for word in ["नमस्कार", "नमस्ते", "हॅलो", "hello", "hi", "hey"]):
        return (
            f"नमस्ते! 🙏 {BUSINESS['name']} में आपका स्वागत है। "
            f"मैं आपकी कैसे मदद कर सकता हूँ? आप लोन, इंश्योरेंस या RTO के बारे में पूछ सकते हैं।"
        )
    
    if any(word in q for word in ["loan", "लोन", "कर्ज", "vehicle", "गाड़ी", "car", "truck", "tractor", "equipment"]):
        return (
            f"हम निम्नलिखित लोन सेवाएँ देते हैं:\n{SERVICES_HINDI}\n\n"
            f"अधिक जानकारी के लिए कृपया कॉल करें: {BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}"
        )
    
    if any(word in q for word in ["insurance", "इंश्योरेंस", "बीमा"]):
        return (
            "हम सभी प्रकार की General Insurance सेवाएँ देते हैं (Vehicle, Health, और अन्य)। "
            f"अधिक जानकारी के लिए कॉल करें: {BUSINESS['phones'][0]}"
        )
    
    if any(word in q for word in ["rto", "आरटीओ", "rc", "noc", "permit", "tax"]):
        return (
            "हम सभी RTO कार्य करते हैं: RC Transfer, NOC, Fitness, Permit, Tax Payment आदि। "
            f"कृपया संपर्क करें: {BUSINESS['phones'][0]}"
        )
    
    if any(word in q for word in ["address", "पता", "location", "कहाँ", "where", "office"]):
        return f"हमारा पता: {BUSINESS['address']}"
    
    if any(word in q for word in ["contact", "संपर्क", "phone", "नंबर", "call", "email", "मेल"]):
        return (
            f"📞 फोन: {BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}\n"
            f"✉️ ईमेल: {BUSINESS['email']}"
        )
    
    if any(word in q for word in ["founder", "मालिक", "शिवकैलाश", "shivkailash"]):
        return f"हमारे संस्थापक: {BUSINESS['founder']}"
    
    if any(word in q for word in ["emi", "हप्ता", "interest", "ब्याज"]):
        return (
            "EMI और ब्याज दर की सटीक जानकारी के लिए कृपया हमें कॉल करें: "
            f"{BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}"
        )
    
    # Default response
    return (
        "क्षमा करें, मैं आपका प्रश्न ठीक से समझ नहीं पाया। कृपया लोन, इंश्योरेंस, RTO, पता या संपर्क के बारे में पूछें। "
        f"या सीधे कॉल करें: {BUSINESS['phones'][0]}"
    )

# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="brand-header">
        <h1>💼 {BUSINESS['name']}</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                f"नमस्ते! 🙏 {BUSINESS['name']} में आपका स्वागत है।\n\n"
                "मैं आपका डिजिटल सहायक हूँ। आप निम्नलिखित विषयों के बारे में पूछ सकते हैं:\n"
                "- वाहन लोन (Commercial New/Used, Car, Tractor, Equipment)\n"
                "- General Insurance (Vehicle, Health, आदि)\n"
                "- RTO सेवाएँ (RC Transfer, NOC, Fitness, Permit, Tax)\n"
                "- पता और संपर्क जानकारी\n\n"
                "कृपया नीचे बॉक्स में अपना प्रश्न लिखें 👇"
            ),
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("अपना प्रश्न यहाँ लिखें..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("सोच रहा हूँ..."):
            time.sleep(0.5)
            response = get_bot_response(prompt)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})