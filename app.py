"""
SK Financial Services - Loan & Financial Solutions App
Founder: Mr. ShivKailash Shrivas
Location: Infront of SBI Bank, Nari Road, Teka Naka, Nagpur
Contact: 7767866654 / 9325299666
Email: shivkailashshrivas83@gmail.com

Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# ---------------------------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="SK Financial Services | Nagpur",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# CONSTANTS / BUSINESS DATA
# ---------------------------------------------------------------------------
BUSINESS = {
    "name": "SK Financial Services",
    "founder": "Mr. ShivKailash Shrivas",
    "address": "Infront of SBI Bank, Nari Road, Teka Naka, Nagpur",
    "phones": ["7767866654", "9325299666"],
    "email": "shivkailashshrivas83@gmail.com",
    "tagline": "Commercial Vehicle Loans • Car Loans • Equipment • Tractor • Insurance • RTO",
}

SERVICES = [
    {
        "title": "Commercial New Vehicle Loan",
        "icon": "🚛",
        "desc": "New commercial vehicles (Truck, Bus, Tempo, etc.) साठी NBFC आणि Non-NBFC Banks मधून loan.",
        "funding": "NBFC + Non-NBFC Banks",
    },
    {
        "title": "Commercial Used Vehicle Loan",
        "icon": "🚚",
        "desc": "Used commercial vehicles साठी fast approval आणि attractive interest rates.",
        "funding": "NBFC + Non-NBFC Banks",
    },
    {
        "title": "Car Loan",
        "icon": "🚗",
        "desc": "New आणि Used car loans — minimal documentation, quick sanction.",
        "funding": "Multiple Banks & NBFCs",
    },
    {
        "title": "Equipment Loan",
        "icon": "🏗️",
        "desc": "Construction, agricultural आणि industrial equipment साठी financing.",
        "funding": "NBFC + Banks",
    },
    {
        "title": "Tractor Loan",
        "icon": "🚜",
        "desc": "New & used tractor loans for farmers — easy EMI options.",
        "funding": "NBFC + Banks",
    },
    {
        "title": "General Insurance",
        "icon": "🛡️",
        "desc": "Vehicle, health आणि general insurance policies — all major insurers.",
        "funding": "All Major Insurance Companies",
    },
    {
        "title": "RTO Services",
        "icon": "📋",
        "desc": "RC transfer, NOC, fitness, permit, tax payment, आणि इतर RTO कामे.",
        "funding": "RTO Nagpur",
    },
]

WHY_US = [
    ("⚡", "Fast Processing", "Quick loan approval with minimal documentation."),
    ("🏦", "NBFC + Bank Network", "Tie-ups with multiple NBFCs & non-NBFC banks for best rates."),
    ("📄", "End-to-End Support", "Loan + Insurance + RTO — all under one roof."),
    ("🤝", "Trusted Local Service", "Based in Nagpur, serving customers with personal attention."),
]

# ---------------------------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .main-header {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        padding: 2rem;
        border-radius: 14px;
        color: #ffffff;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .main-header h1 { color: #ffffff; margin-bottom: 0.3rem; }
    .main-header p  { color: #d0e1f9; margin: 0; }

    .service-card {
        background: #ffffff;
        border: 1px solid #e0e6ef;
        border-radius: 12px;
        padding: 1.2rem;
        height: 100%;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        transition: transform 0.15s ease;
    }
    .service-card:hover { transform: translateY(-3px); }
    .service-card h4 { color: #1f3a5f; margin-bottom: 0.3rem; }
    .service-card p  { color: #4a5568; font-size: 0.92rem; }
    .service-card .badge {
        display: inline-block;
        background: #eaf3ff;
        color: #1f3a5f;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        margin-top: 0.4rem;
    }

    .contact-box {
        background: #f7fafc;
        border-left: 5px solid #2c5364;
        padding: 1rem 1.2rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    .footer {
        text-align: center;
        color: #7a8899;
        font-size: 0.85rem;
        padding: 2rem 0 1rem 0;
        border-top: 1px solid #e0e6ef;
        margin-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"## 💰 {BUSINESS['name']}")
    st.caption(BUSINESS["tagline"])
    st.markdown("---")

    page = st.radio(
        "Navigate",
        [
            "🏠 Home",
            "🏦 Services",
            "🧮 EMI Calculator",
            "📝 Loan Enquiry",
            "📞 Contact Us",
            "🤖 AI Assistant",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("### 📞 Quick Contact")
    for ph in BUSINESS["phones"]:
        st.markdown(f"- 📱 **{ph}**")
    st.markdown(f"- ✉️ {BUSINESS['email']}")
    st.markdown(f"- 📍 {BUSINESS['address']}")

    st.markdown("---")
    st.caption(f"Founder: {BUSINESS['founder']}")

# ---------------------------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------------------------
if page == "🏠 Home":
    st.markdown(
        f"""
        <div class="main-header">
            <h1>💰 {BUSINESS['name']}</h1>
            <p>{BUSINESS['tagline']}</p>
            <p style="margin-top:0.8rem;font-size:0.9rem;">
                📍 {BUSINESS['address']} &nbsp;|&nbsp; 📱 {' / '.join(BUSINESS['phones'])}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)
    stats = [
        ("7+", "Services"),
        ("NBFC + Banks", "Funding Partners"),
        ("Fast", "Approval"),
        ("Nagpur", "Local Trust"),
    ]
    for col, (val, label) in zip([col1, col2, col3, col4], stats):
        with col:
            st.metric(label, val)

    st.markdown("## Why Choose Us?")
    cols = st.columns(2)
    for i, (icon, title, desc) in enumerate(WHY_US):
        with cols[i % 2]:
            st.markdown(
                f"""
                <div class="service-card">
                    <h4>{icon} {title}</h4>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("## Our Services")
    cols = st.columns(3)
    for i, svc in enumerate(SERVICES):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="service-card">
                    <h4>{svc['icon']} {svc['title']}</h4>
                    <p>{svc['desc']}</p>
                    <span class="badge">{svc['funding']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ---------------------------------------------------------------------------
# SERVICES PAGE
# ---------------------------------------------------------------------------
elif page == "🏦 Services":
    st.title("🏦 Our Services")
    st.write(
        "SK Financial Services offers a complete range of vehicle loan, "
        "equipment loan, insurance, and RTO services — all under one roof."
    )
    st.markdown("---")

    for svc in SERVICES:
        with st.container():
            c1, c2 = st.columns([1, 6])
            with c1:
                st.markdown(f"# {svc['icon']}")
            with c2:
                st.subheader(svc["title"])
                st.write(svc["desc"])
                st.caption(f"Funding Partners: {svc['funding']}")
        st.markdown("---")

# ---------------------------------------------------------------------------
# EMI CALCULATOR
# ---------------------------------------------------------------------------
elif page == "🧮 EMI Calculator":
    st.title("🧮 EMI Calculator")
    st.write("Loan amount, interest rate आणि tenure टाकून EMI पहा.")

    col1, col2 = st.columns(2)
    with col1:
        principal = st.number_input(
            "Loan Amount (₹)", min_value=10000, max_value=100000000,
            value=500000, step=10000,
        )
        rate = st.slider("Annual Interest Rate (%)", 6.0, 24.0, 11.0, 0.25)
    with col2:
        tenure_years = st.slider("Tenure (Years)", 1, 10, 5)
        processing_fee_pct = st.slider("Processing Fee (%)", 0.0, 3.0, 1.0, 0.1)

    n = tenure_years * 12
    r = rate / (12 * 100)
    emi = principal * r * (1 + r) ** n / ((1 + r) ** n - 1) if r > 0 else principal / n
    total_payment = emi * n
    total_interest = total_payment - principal
    processing_fee = principal * processing_fee_pct / 100

    st.markdown("---")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Monthly EMI", f"₹ {emi:,.0f}")
    m2.metric("Total Interest", f"₹ {total_interest:,.0f}")
    m3.metric("Total Payment", f"₹ {total_payment:,.0f}")
    m4.metric("Processing Fee", f"₹ {processing_fee:,.0f}")

    st.info(
        "ℹ️ हा फक्त अंदाजे (indicative) EMI calculation आहे. "
        "Final EMI bank/NBFC च्या policy नुसार बदलू शकते. "
        "Exact quote साठी आम्हाला call करा."
    )

    # Amortization (yearly)
    st.subheader("📊 Yearly Breakdown")
    rows = []
    balance = principal
    for y in range(1, tenure_years + 1):
        year_interest = 0
        year_principal = 0
        for _ in range(12):
            interest_part = balance * r
            principal_part = emi - interest_part
            year_interest += interest_part
            year_principal += principal_part
            balance -= principal_part
        rows.append(
            {
                "Year": y,
                "Principal Paid": round(year_principal),
                "Interest Paid": round(year_interest),
                "Balance": max(round(balance), 0),
            }
        )
    st.dataframe(pd.DataFrame(rows), use_container_width=True)

# ---------------------------------------------------------------------------
# LOAN ENQUIRY FORM
# ---------------------------------------------------------------------------
elif page == "📝 Loan Enquiry":
    st.title("📝 Loan Enquiry Form")
    st.write("खालील form भरा — आमची team तुम्हाला लवकरात लवकर contact करेल.")

    with st.form("enquiry_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name *")
            phone = st.text_input("Mobile Number *")
            city = st.text_input("City", value="Nagpur")
        with c2:
            service = st.selectbox(
                "Service Required *",
                [s["title"] for s in SERVICES],
            )
            loan_amount = st.number_input(
                "Approx. Loan Amount (₹)", min_value=0, step=10000, value=0
            )
            vehicle_type = st.selectbox(
                "Vehicle / Asset Type",
                ["New Commercial Vehicle", "Used Commercial Vehicle",
                 "Car (New)", "Car (Used)", "Equipment", "Tractor", "Other"],
            )
        message = st.text_area("Additional Details (optional)")

        submitted = st.form_submit_button("✅ Submit Enquiry")

    if submitted:
        if not name or not phone:
            st.error("⚠️ कृपया Name आणि Mobile Number भरा.")
        else:
            enquiry = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "name": name,
                "phone": phone,
                "city": city,
                "service": service,
                "vehicle_type": vehicle_type,
                "loan_amount": loan_amount,
                "message": message,
            }
            # Store in session (for demo). In production -> Google Sheet / DB / Email.
            st.session_state.setdefault("enquiries", []).append(enquiry)

            st.success("🎉 धन्यवाद! तुमची enquiry successfully submit झाली आहे.")
            st.info(
                f"आमची team तुम्हाला **{phone}** वर लवकरच contact करेल. "
                f"Urgent साठी call करा: {' / '.join(BUSINESS['phones'])}"
            )
            with st.expander("📋 Enquiry Summary"):
                st.json(enquiry)

    # Show session enquiries
    if st.session_state.get("enquiries"):
        st.markdown("---")
        st.subheader("📥 Submitted Enquiries (this session)")
        st.dataframe(pd.DataFrame(st.session_state["enquiries"]), use_container_width=True)

# ---------------------------------------------------------------------------
# CONTACT PAGE
# ---------------------------------------------------------------------------
elif page == "📞 Contact Us":
    st.title("📞 Contact SK Financial Services")

    st.markdown(
        f"""
        <div class="contact-box">
            <h4>🏢 {BUSINESS['name']}</h4>
            <p><b>Founder:</b> {BUSINESS['founder']}</p>
            <p><b>Address:</b> {BUSINESS['address']}</p>
            <p><b>Phone:</b> {' / '.join(BUSINESS['phones'])}</p>
            <p><b>Email:</b> {BUSINESS['email']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 📱 Call / WhatsApp")
        for ph in BUSINESS["phones"]:
            st.markdown(f"- [{ph}](tel:{ph})")
        st.markdown(f"- ✉️ [{BUSINESS['email']}](mailto:{BUSINESS['email']})")
    with c2:
        st.markdown("### 🗺️ Location")
        st.markdown(f"**{BUSINESS['address']}**")
        # Google Maps link (search-based, no API key needed)
        maps_url = (
            "https://www.google.com/maps/search/?api=1&query="
            + BUSINESS["address"].replace(" ", "+")
        )
        st.markdown(f"[📍 Open in Google Maps]({maps_url})")

    st.markdown("---")
    st.markdown("### 🕒 Office Hours")
    st.write("- Monday – Saturday: 10:00 AM – 7:00 PM")
    st.write("- Sunday: By appointment")

# ---------------------------------------------------------------------------
# AI ASSISTANT (placeholder — ready for AI Agent integration)
# ---------------------------------------------------------------------------
elif page == "🤖 AI Assistant":
    st.title("🤖 SK Financial AI Assistant")
    st.caption(
        "हा section नंतर AI Agent (LLM + tools) integrate करण्यासाठी तयार आहे. "
        "सध्या rule-based replies देतो."
    )

    # Knowledge base (nंतर LLM / RAG ने replace करता येईल)
    KB = {
        "loan": "आम्ही Commercial New/Used Vehicle, Car, Equipment, आणि Tractor loans देतो — NBFC आणि Non-NBFC banks कडून.",
        "car": "Car loan (New & Used) available — minimal documentation, quick approval.",
        "truck": "Commercial vehicle loan (New/Used) — NBFC आणि banks कडून attractive rates.",
        "tractor": "Tractor loan for farmers — new & used दोन्ही available.",
        "insurance": "General Insurance — vehicle, health, आणि other policies.",
        "rto": "RTO कामे: RC transfer, NOC, fitness, permit, tax — सर्व service available.",
        "contact": f"Call: {' / '.join(BUSINESS['phones'])} | Email: {BUSINESS['email']}",
        "address": BUSINESS["address"],
        "emi": "EMI Calculator page वापरा — loan amount, rate, tenure टाकून EMI पहा.",
    }

    if "chat" not in st.session_state:
        st.session_state.chat = [
            {"role": "assistant",
             "content": "नमस्कार! 🙏 मी SK Financial Services चा assistant. "
                        "Loan, Insurance, किंवा RTO बद्दल विचारा."}
        ]

    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("तुमचा question लिहा...")
    if user_input:
        st.session_state.chat.append({"role": "user", "content": user_input})
        q = user_input.lower()
        reply = None
        for key, ans in KB.items():
            if key in q:
                reply = ans
                break
        if reply is None:
            reply = (
                "माफ करा, मला exact answer सापडला नाही. कृपया आम्हाला call करा: "
                f"{' / '.join(BUSINESS['phones'])} किंवा email: {BUSINESS['email']}"
            )
        st.session_state.chat.append({"role": "assistant", "content": reply})
        st.rerun()

# ---------------------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="footer">
        © {datetime.now().year} {BUSINESS['name']} — {BUSINESS['address']}<br>
        Founder: {BUSINESS['founder']} | 📱 {' / '.join(BUSINESS['phones'])} | ✉️ {BUSINESS['email']}
    </div>
    """,
    unsafe_allow_html=True,
)