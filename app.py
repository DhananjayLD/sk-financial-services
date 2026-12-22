import streamlit as st

# ================= पेज कॉन्फिग =================
st.set_page_config(
    page_title="Raajam AI Digital Biz | Digital Marketing Services",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ================= कस्टम CSS (Orange Theme + White BG) =================
st.markdown("""
<style>
    /* मुख्य पांढरी पार्श्वभूमी */
    .stApp {
        background-color: #ffffff;
    }
    html, body, [class*="css"] {
        font-family: 'Segoe UI', 'Poppins', sans-serif;
    }

    /* ===== टॉप मेनू बार ===== */
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #ffffff;
        padding: 14px 30px;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(255,107,53,0.12);
        margin-bottom: 25px;
        border: 1px solid #ffe3d3;
    }
    .navbar .logo {
        font-size: 1.4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ff6b35, #ff9f1c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .navbar .menu a {
        text-decoration: none;
        color: #333;
        font-weight: 600;
        margin-left: 28px;
        font-size: 1rem;
        transition: color 0.2s;
    }
    .navbar .menu a:hover {
        color: #ff6b35;
    }

    /* ===== हिरो सेक्शन ===== */
    .hero {
        background: linear-gradient(135deg, #ff6b35 0%, #ff9f1c 50%, #ffbf69 100%);
        padding: 70px 40px;
        border-radius: 24px;
        color: white;
        text-align: center;
        box-shadow: 0 15px 45px rgba(255,107,53,0.35);
        margin-bottom: 35px;
        position: relative;
        overflow: hidden;
    }
    .hero h1 {
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 12px;
        letter-spacing: -1px;
    }
    .hero p {
        font-size: 1.3rem;
        opacity: 0.95;
        max-width: 700px;
        margin: 0 auto;
    }

    /* ===== स्टॅट बॉक्स ===== */
    .stat-box {
        border-radius: 18px;
        padding: 30px 20px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 25px rgba(0,0,0,0.12);
    }
    .stat-box h2 {
        font-size: 2.6rem;
        font-weight: 800;
        margin: 0;
    }
    .stat-box p {
        font-size: 1rem;
        opacity: 0.95;
        margin-top: 6px;
    }
    .stat-1 { background: linear-gradient(135deg, #ff6b35, #ee5a24); }
    .stat-2 { background: linear-gradient(135deg, #ff9f1c, #ffbf69); }
    .stat-3 { background: linear-gradient(135deg, #f72585, #b5179e); }

    /* ===== सेक्शन शीर्षक ===== */
    .section-title {
        text-align: center;
        font-size: 2.2rem;
        font-weight: 800;
        color: #1a1a2e;
        margin-bottom: 8px;
    }
    .section-sub {
        text-align: center;
        color: #666;
        font-size: 1.05rem;
        margin-bottom: 30px;
    }

    /* ===== सर्व्हिस कार्ड ===== */
    .service-card {
        background: #ffffff;
        border: 1px solid #ffe3d3;
        border-radius: 18px;
        padding: 28px 20px;
        text-align: center;
        transition: transform 0.3s, box-shadow 0.3s;
        height: 100%;
        box-shadow: 0 4px 15px rgba(255,107,53,0.08);
    }
    .service-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(255,107,53,0.25);
        border-color: #ff6b35;
    }
    .service-card .icon {
        font-size: 2.6rem;
        margin-bottom: 12px;
    }
    .service-card h3 {
        color: #1a1a2e;
        font-size: 1.15rem;
        margin-bottom: 8px;
    }
    .service-card p {
        color: #666;
        font-size: 0.9rem;
        line-height: 1.5;
    }

    /* ===== का निवडावे ===== */
    .why-box {
        background: linear-gradient(135deg, #fff5ee 0%, #ffe8d6 100%);
        border-radius: 20px;
        padding: 30px 35px;
        border: 1px solid #ffd4b8;
        box-shadow: 0 4px 20px rgba(255,107,53,0.08);
    }
    .why-box ul {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    .why-box li {
        color: #333;
        font-size: 1.1rem;
        line-height: 2.2;
        border-bottom: 1px dashed #ffd4b8;
        padding: 6px 0;
    }
    .why-box li:last-child { border-bottom: none; }

    /* ===== संपर्क कार्ड ===== */
    .contact-card {
        background: #ffffff;
        border-radius: 18px;
        padding: 28px;
        border: 1px solid #ffe3d3;
        box-shadow: 0 4px 20px rgba(255,107,53,0.08);
        height: 100%;
    }
    .contact-card h3 {
        color: #ff6b35;
        margin-bottom: 12px;
    }
    .contact-card p {
        color: #333;
        font-size: 1.05rem;
        line-height: 1.9;
    }
    .contact-card a {
        color: #ee5a24;
        font-weight: 600;
        text-decoration: none;
    }

    /* ===== बटन ===== */
    .stButton>button {
        background: linear-gradient(135deg, #ff6b35 0%, #ff9f1c 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 12px 36px;
        font-weight: 600;
        font-size: 1rem;
        box-shadow: 0 6px 20px rgba(255,107,53,0.35);
    }
    .stButton>button:hover {
        opacity: 0.92;
        box-shadow: 0 8px 25px rgba(255,107,53,0.5);
    }

    /* ===== फूटर ===== */
    .footer {
        background: linear-gradient(135deg, #1a1a2e, #ff6b35);
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        color: #fff;
        margin-top: 45px;
    }
    .footer .brand {
        font-size: 1.3rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 8px;
    }
    .footer p { margin: 4px 0; font-size: 0.95rem; }

    /* ===== इमेज गॅलरी ===== */
    .img-card {
        border-radius: 18px;
        overflow: hidden;
        box-shadow: 0 8px 25px rgba(255,107,53,0.15);
        border: 2px solid #ffe3d3;
    }
    .img-card img {
        width: 100%;
        height: 260px;
        object-fit: cover;
        display: block;
    }
</style>
""", unsafe_allow_html=True)

# ================= टॉप मेनू बार =================
st.markdown("""
<div class="navbar">
    <div class="logo">🚀 Raajam AI Digital Biz</div>
    <div class="menu">
        <a href="#home">मुख्यपृष्ठ</a>
        <a href="#services">सेवा</a>
        <a href="#gallery">गॅलरी</a>
        <a href="#why">का निवडावे</a>
        <a href="#contact">संपर्क</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ================= हिरो सेक्शन =================
st.markdown("""
<div class="hero" id="home">
    <h1>🚀 Raajam AI Digital Biz</h1>
    <p>सर्व डिजिटल सेवा एकाच ठिकाणी — तुमच्या व्यवसायाला ऑनलाइन यशाच्या शिखरावर नेऊ</p>
</div>
""", unsafe_allow_html=True)

# ================= स्टॅट्स =================
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="stat-box stat-1">
        <h2>2+</h2>
        <p>वर्षांचा डिजिटल मार्केटिंग अनुभव</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="stat-box stat-2">
        <h2>400+</h2>
        <p>तयार केलेल्या जाहिराती</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-box stat-3">
        <h2>100%</h2>
        <p>ग्राहक समाधानाचे लक्ष्य</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ================= सेवा विभाग =================
st.markdown('<div id="services"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">🎯 सर्व डिजिटल सेवा</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">तुमच्या व्यवसायाच्या वाढीसाठी सर्वसमावेशक डिजिटल उपाय</div>', unsafe_allow_html=True)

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

# ================= गॅलरी: भारतीय चेहरे + डिजिटल वर्ल्ड =================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div id="gallery"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">📸 भारतीय चेहरे + डिजिटल वर्ल्ड</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">आमचे ग्राहक आणि डिजिटल यशाचा प्रवास</div>', unsafe_allow_html=True)

gallery_images = [
    ("https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&q=80", "भारतीय व्यावसायिक + डिजिटल नेटवर्क"),
    ("https://images.unsplash.com/photo-1580894732444-8ecded7900cd?w=600&q=80", "महिला उद्योजक + सोशल मीडिया"),
    ("https://images.unsplash.com/photo-1560250097-0b93528c311a?w=600&q=80", "टीम + डिजिटल स्ट्रॅटेजी"),
]

gcols = st.columns(3)
for i, (img_url, caption) in enumerate(gallery_images):
    with gcols[i]:
        st.markdown(f"""
        <div class="img-card">
            <img src="{img_url}" alt="{caption}">
        </div>
        <p style="text-align:center;color:#666;margin-top:10px;font-size:0.95rem;">{caption}</p>
        """, unsafe_allow_html=True)

# ================= का निवडावे =================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div id="why"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">💡 का निवडावे Raajam AI?</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">आम्ही फक्त सेवा देत नाही — परिणाम देतो</div>', unsafe_allow_html=True)

st.markdown("""
<div class="why-box">
    <ul>
        <li>✅ <b>2+ वर्षांचा</b> प्रत्यक्ष डिजिटल मार्केटिंग अनुभव</li>
        <li>✅ <b>400+ जाहिराती</b> तयार केल्या — प्रमाणित परिणाम</li>
        <li>✅ <b>AI-सक्षम</b> मार्केटिंग धोरणे — स्पर्धेपेक्षा पुढे</li>
        <li>✅ <b>नागपूरमधून</b> स्थानिक आणि जागतिक ग्राहकांना सेवा</li>
        <li>✅ <b>पारदर्शक रिपोर्टिंग</b> — प्रत्येक रुपयाचा हिशोब</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# ================= संपर्क विभाग =================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">📞 संपर्क करा</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">आजच संपर्क करा आणि तुमच्या व्यवसायाची डिजिटल वाढ सुरू करा</div>', unsafe_allow_html=True)

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("""
    <div class="contact-card">
        <h3>📍 पत्ता</h3>
        <p>
            Near Medical Square,<br>
            Nagpur (M.S.) - 440003<br>
            Maharashtra, India
        </p>
        <h3 style="margin-top:20px;">📱 मोबाइल</h3>
        <p>
            <a href="tel:+917263971515">+91 7263971515</a>
        </p>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="contact-card">
        <h3>✉️ संपर्क फॉर्म</h3>
        <p>खालील फॉर्म भरा, आम्ही लवकरच संपर्क करू.</p>
    </div>
    """, unsafe_allow_html=True)

# स्ट्रीमलिट संपर्क फॉर्म
with st.form("contact_form"):
    name = st.text_input("तुमचे नाव")
    phone = st.text_input("मोबाइल नंबर")
    service = st.selectbox(
        "कोणती सेवा हवी?",
        ["SEO ऑप्टिमायझेशन", "सोशल मीडिया मार्केटिंग",
         "Google Ads", "कंटेंट मार्केटिंग", "इतर"],
    )
    message = st.text_area("तुमचा संदेश")
    submitted = st.form_submit_button("📤 संदेश पाठवा")
    if submitted:
        st.success(f"धन्यवाद {name}! तुमचा संदेश मिळाला. आम्ही लवकरच {phone} वर संपर्क करू.")

# ================= फूटर =================
st.markdown("""
<div class="footer">
    <div class="brand">🚀 Raajam AI Digital Biz</div>
    <p>सर्व डिजिटल सेवा | Near Medical Square, Nagpur (M.S.) - 440003</p>
    <p>📱 +91 7263971515</p>
    <p style="margin-top:15px;font-size:0.85rem;">© 2026 Raajam AI Digital Biz. सर्व हक्क राखीव.</p>
</div>
""", unsafe_allow_html=True)