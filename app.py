import streamlit as st

# ---------- पेज कॉन्फिग ----------
st.set_page_config(
    page_title="Raajam AI Digital Biz | Digital Marketing Services",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- कस्टम CSS ----------
st.markdown("""
<style>
    /* मुख्य फॉन्ट आणि रंग */
    html, body, [class*="css"] {
        font-family: 'Segoe UI', 'Poppins', sans-serif;
    }
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    /* हिरो सेक्शन */
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 60px 40px;
        border-radius: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 40px rgba(102,126,234,0.4);
        margin-bottom: 30px;
    }
    .hero h1 {
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 10px;
        letter-spacing: -1px;
    }
    .hero p {
        font-size: 1.3rem;
        opacity: 0.95;
    }
    /* सर्व्हिस कार्ड */
    .service-card {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 16px;
        padding: 28px 20px;
        text-align: center;
        transition: transform 0.3s, box-shadow 0.3s;
        height: 100%;
    }
    .service-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(102,126,234,0.35);
        border-color: #667eea;
    }
    .service-card .icon {
        font-size: 2.5rem;
        margin-bottom: 12px;
    }
    .service-card h3 {
        color: #ffffff;
        font-size: 1.15rem;
        margin-bottom: 8px;
    }
    .service-card p {
        color: #c9c9e0;
        font-size: 0.9rem;
    }
    /* स्टॅट बॉक्स */
    .stat-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 30px 20px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 25px rgba(102,126,234,0.3);
    }
    .stat-box h2 {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
    }
    .stat-box p {
        font-size: 1rem;
        opacity: 0.9;
        margin-top: 5px;
    }
    /* फूटर */
    .footer {
        background: rgba(0,0,0,0.3);
        border-radius: 16px;
        padding: 25px;
        text-align: center;
        color: #aaa;
        margin-top: 40px;
        border: 1px solid rgba(255,255,255,0.1);
    }
    /* बटन */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 12px 36px;
        font-weight: 600;
        font-size: 1rem;
    }
    .stButton>button:hover {
        opacity: 0.9;
        box-shadow: 0 6px 20px rgba(102,126,234,0.5);
    }
</style>
""", unsafe_allow_html=True)

# ---------- हिरो सेक्शन ----------
st.markdown("""
<div class="hero">
    <h1>🚀 Raajam AI Digital Biz</h1>
    <p>सर्व डिजिटल सेवा एकाच ठिकाणी — तुमच्या व्यवसायाला ऑनलाइन यशाच्या शिखरावर नेऊ</p>
</div>
""", unsafe_allow_html=True)

# ---------- स्टॅट्स ----------
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="stat-box">
        <h2>2+</h2>
        <p>वर्षांचा डिजिटल मार्केटिंग अनुभव</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="stat-box">
        <h2>400+</h2>
        <p>तयार केलेल्या जाहिराती</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-box">
        <h2>100%</h2>
        <p>ग्राहक समाधानाचे लक्ष्य</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------- सेवा विभाग ----------
st.markdown("<h2 style='color:#fff;text-align:center;'>🎯 सर्व डिजिटल सेवा</h2>", unsafe_allow_html=True)
st.markdown("<p style='color:#aaa;text-align:center;margin-bottom:30px;'>तुमच्या व्यवसायाच्या वाढीसाठी सर्वसमावेशक डिजिटल उपाय</p>", unsafe_allow_html=True)

services = [
    ("🔍", "SEO ऑप्टिमायझेशन", "Google शोधात तुमची वेबसाइट पहिल्या पानावर आणा."),
    ("📱", "सोशल मीडिया मार्केटिंग", "Facebook, Instagram, LinkedIn वर ब्रँड वाढवा."),
    ("💰", "Google Ads (PPC)", "कमी खर्चात जास्त ग्राहक मिळवा, ROI वाढवा."),
    ("✍️", "कंटेंट मार्केटिंग", "आकर्षक ब्लॉग, व्हिडिओ आणि पोस्ट तयार करा."),
    ("📧", "ईमेल मार्केटिंग", "ग्राहकांशी थेट संपर्क ठेवा आणि विक्री वाढवा."),
    ("🎨", "ग्राफिक्स डिझाइन", "प्रभावी जाहिराती आणि ब्रँड साहित्य तयार करा."),
    ("📊", "अॅनालिटिक्स व रिपोर्टिंग", "डेटावर आधारित निर्णय घ्या, प्रगती ट्रॅक करा."),
    ("🤖", "AI मार्केटिंग साधने", "AI वापरून मार्केटिंग अधिक स्मार्ट बनवा."),
]

cols = st.columns(4)
for i, (icon, title, desc) in enumerate(services):
    with cols[i % 4]:
        st.markdown(f"""
        <div class="service-card">
            <div class="icon">{icon}</div>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)
    if i % 4 == 3:
        st.markdown("<br>", unsafe_allow_html=True)

# ---------- का निवडावे आम्हाला ----------
st.markdown("<br><h2 style='color:#fff;text-align:center;'>💡 का निवडावे Raajam AI?</h2>", unsafe_allow_html=True)
st.markdown("""
<div style='background:rgba(255,255,255,0.06);border-radius:16px;padding:25px;border:1px solid rgba(255,255,255,0.1);'>
<ul style='color:#ddd;font-size:1.05rem;line-height:2;'>
    <li>✅ <b>2+ वर्षांचा</b> प्रत्यक्ष डिजिटल मार्केटिंग अनुभव</li>
    <li>✅ <b>400+ जाहिराती</b> तयार केल्या — प्रमाणित परिणाम</li>
    <li>✅ <b>AI-सक्षम</b> मार्केटिंग धोरणे — स्पर्धेपेक्षा पुढे</li>
    <li>✅ <b>नागपूरमधून</b> स्थानिक आणि जागतिक ग्राहकांना सेवा</li>
    <li>✅ <b>पारदर्शक रिपोर्टिंग</b> — प्रत्येक रुपयाचा हिशोब</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ---------- संपर्क विभाग ----------
st.markdown("<br><h2 style='color:#fff;text-align:center;'>📞 संपर्क करा</h2>", unsafe_allow_html=True)

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("""
    <div style='background:rgba(255,255,255,0.08);border-radius:16px;padding:25px;border:1px solid rgba(255,255,255,0.15);'>
        <h3 style='color:#667eea;'>📍 पत्ता</h3>
        <p style='color:#ddd;font-size:1.05rem;line-height:1.8;'>
            Near Medical Square,<br>
            Nagpur (M.S.) - 440003<br>
            Maharashtra, India
        </p>
        <h3 style='color:#667eea;margin-top:20px;'>📱 मोबाइल</h3>
        <p style='color:#ddd;font-size:1.05rem;'>
            <a href="tel:+917263971515" style='color:#8ab4f8;text-decoration:none;'>+91 7263971515</a>
        </p>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div style='background:rgba(255,255,255,0.08);border-radius:16px;padding:25px;border:1px solid rgba(255,255,255,0.15);'>
        <h3 style='color:#667eea;'>✉️ संपर्क फॉर्म</h3>
        <p style='color:#ddd;'>खालील फॉर्म भरा, आम्ही लवकरच संपर्क करू.</p>
    </div>
    """, unsafe_allow_html=True)

# स्ट्रीमलिट संपर्क फॉर्म
with st.form("contact_form"):
    name = st.text_input("तुमचे नाव")
    phone = st.text_input("मोबाइल नंबर")
    service = st.selectbox("कोणती सेवा हवी?", 
                           ["SEO ऑप्टिमायझेशन", "सोशल मीडिया मार्केटिंग", 
                            "Google Ads", "कंटेंट मार्केटिंग", "इतर"])
    message = st.text_area("तुमचा संदेश")
    submitted = st.form_submit_button("📤 संदेश पाठवा")
    if submitted:
        st.success(f"धन्यवाद {name}! तुमचा संदेश मिळाला. आम्ही लवकरच {phone} वर संपर्क करू.")

# ---------- फूटर ----------
st.markdown("""
<div class="footer">
    <p style='font-size:1.1rem;color:#fff;font-weight:600;'>🚀 Raajam AI Digital Biz</p>
    <p>सर्व डिजिटल सेवा | Near Medical Square, Nagpur (M.S.) - 440003</p>
    <p>📱 +91 7263971515</p>
    <p style='margin-top:15px;font-size:0.85rem;'>© 2026 Raajam AI Digital Biz. सर्व हक्क राखीव.</p>
</div>
""", unsafe_allow_html=True)