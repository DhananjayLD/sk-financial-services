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
# CUSTOM CSS - फक्त मुख्य नाव दिसण्यासाठी आणि चॅट सुंदर दिसण्यासाठी
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    /* साईडबार लपवा */
    [data-testid="stSidebar"] { display: none; }
    
    /* मुख्य भाग मध्यभागी आणि स्वच्छ */
    .block-container {
        max-width: 850px;
        padding-top: 2rem;
        padding-bottom: 5rem;
    }
    
    /* हेडर */
    .brand-header {
        text-align: center;
        padding: 1.2rem 0 1.8rem 0;
        border-bottom: 2px solid #e2e8f0;
        margin-bottom: 1.5rem;
    }
    .brand-header h1 {
        color: #0f2027;
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: 0.5px;
    }
    
    /* चॅट मेसेज */
    .stChatMessage {
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# BUSINESS INFORMATION (AI Agent चा मेंदू)
# ---------------------------------------------------------------------------
BUSINESS = {
    "name": "SK Financial & Insurance Services",
    "founder": "Mr. ShivKailash Shrivas",
    "address": "Infront of SBI Bank, Nari Road, Teka Naka, Nagpur",
    "phones": ["7767866654", "9325299666"],
    "email": "shivkailashshrivas83@gmail.com",
}

SERVICES = """
आमच्या सेवा:
1. Commercial New Vehicle Loan (NBFC + Non-NBFC Banks)
2. Commercial Used Vehicle Loan (NBFC + Non-NBFC Banks)
3. Car Loan (New & Used)
4. Equipment Loan (Construction, Agricultural, Industrial)
5. Tractor Loan (New & Used)
6. General Insurance (Vehicle, Health, Other)
7. RTO Services (RC Transfer, NOC, Fitness, Permit, Tax Payment)
"""

# ---------------------------------------------------------------------------
# AI CHATBOT LOGIC (Rule-based + सर्व माहिती)
# ---------------------------------------------------------------------------
def get_bot_response(user_query):
    q = user_query.lower()
    
    if any(word in q for word in ["नमस्कार", "हॅलो", "hello", "hi", "hey"]):
        return (
            f"नमस्कार! 🙏 {BUSINESS['name']} मध्ये आपले स्वागत आहे. "
            f"मी आपली कशी मदत करू शकतो? आपण लोन, इन्शुरन्स किंवा RTO बद्दल विचारू शकता."
        )
    
    if any(word in q for word in ["loan", "लोन", "कर्ज", "vehicle", "गाडी", "car", "truck", "tractor", "equipment"]):
        return (
            f"आम्ही खालील लोन सेवा देतो:\n{SERVICES}\n\n"
            f"अधिक माहितीसाठी कृपया कॉल करा: {BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}"
        )
    
    if any(word in q for word in ["insurance", "इन्शुरन्स", "विमा"]):
        return (
            "आम्ही सर्व प्रकारच्या General Insurance सेवा देतो (Vehicle, Health, आणि इतर). "
            f"अधिक माहितीसाठी कॉल करा: {BUSINESS['phones'][0]}"
        )
    
    if any(word in q for word in ["rto", "आरटीओ", "rc", "nocar", "noc", "permit", "tax"]):
        return (
            "आम्ही सर्व RTO कामे करतो: RC Transfer, NOC, Fitness, Permit, Tax Payment इत्यादी. "
            f"कृपया संपर्क साधा: {BUSINESS['phones'][0]}"
        )
    
    if any(word in q for word in ["address", "पत्ता", "location", "कुठे", "where", "office"]):
        return f"आमचा पत्ता: {BUSINESS['address']}"
    
    if any(word in q for word in ["contact", "संपर्क", "phone", "नंबर", "call", "email", "मेल"]):
        return (
            f"📞 फोन: {BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}\n"
            f"✉️ ईमेल: {BUSINESS['email']}"
        )
    
    if any(word in q for word in ["founder", "मालक", "शिवकैलाश", "shivkailash"]):
        return f"आमचे संस्थापक: {BUSINESS['founder']}"
    
    if any(word in q for word in ["emi", "हप्ता", "interest", "व्याज"]):
        return (
            "EMI आणि व्याजदराबद्दल अचूक माहितीसाठी कृपया आम्हाला कॉल करा: "
            f"{BUSINESS['phones'][0]} / {BUSINESS['phones'][1]}"
        )
    
    # डिफॉल्ट उत्तर
    return (
        "माफ करा, मला तुमचा प्रश्न नीट समजला नाही. कृपया लोन, इन्शुरन्स, RTO, पत्ता किंवा संपर्काबद्दल विचारा. "
        f"किंवा थेट कॉल करा: {BUSINESS['phones'][0]}"
    )

# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
# मुख्य हेडर - फक्त नाव
st.markdown(
    f"""
    <div class="brand-header">
        <h1>💼 {BUSINESS['name']}</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

# चॅट इतिहास तयार करा
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                f"नमस्कार! 🙏 {BUSINESS['name']} मध्ये आपले स्वागत आहे.\n\n"
                "मी आपला डिजिटल सहाय्यक आहे. आपण खालील विषयांबद्दल विचारू शकता:\n"
                "- वाहन लोन (Commercial, Car, Tractor, Equipment)\n"
                "- General Insurance\n"
                "- RTO सेवा\n"
                "- पत्ता आणि संपर्क माहिती"
            ),
        }
    ]

# जुने मेसेज दाखवा
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# नवीन इनपुट
if prompt := st.chat_input("तुमचा प्रश्न येथे लिहा..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("विचार करत आहे..."):
            time.sleep(0.5)
            response = get_bot_response(prompt)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})