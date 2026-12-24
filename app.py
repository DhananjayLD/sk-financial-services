import streamlit as st
import gspread
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google import genai
from google.genai import types
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload, MediaIoBaseDownload
from datetime import datetime
import os
import io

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
# OWNER CREDENTIALS
# ---------------------------------------------------------------------------
OWNER_USERNAME = "shivkailash"
OWNER_PASSWORD = "SK@Financial2025"

# Google Drive Folder ID
DRIVE_FOLDER_ID = "1IV6EzV9YuipWBrxywXz-1mWh7H9hqa7JsBDNKQx5Q5w/edit?gid=857175160#gid=857175160"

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
# GOOGLE SERVICES SETUP (OAuth)
# ---------------------------------------------------------------------------
def get_google_services():
    try:
        oauth = st.secrets["oauth"]
        scopes = [
            "https://www.googleapis.com/auth/drive",
            "https://www.googleapis.com/auth/spreadsheets"
        ]
        creds = Credentials(
            token=None,
            refresh_token=oauth["refresh_token"],
            token_uri="https://oauth2.googleapis.com/token",
            client_id=oauth["client_id"],
            client_secret=oauth["client_secret"],
            scopes=scopes
        )
        creds.refresh(Request())

        sheets_client = gspread.authorize(creds)
        drive_service = build("drive", "v3", credentials=creds)
        return sheets_client, drive_service
    except Exception as e:
        st.warning(f"⚠️ Google connection failed: {e}")
        return None, None

def get_enquiry_sheet(sheets_client):
    try:
        return sheets_client.open("SK_Financial_Enquiries").sheet1
    except Exception:
        return None

def get_documents_sheet(sheets_client):
    try:
        return sheets_client.open("SK_Financial_Enquiries").worksheet("SK_Documents")
    except Exception:
        return None

# ---------------------------------------------------------------------------
# TABS
# ---------------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs([
    "📝 Loan ya Insurance ke liye Apply kare",
    "💬 Chat kare",
    "📄 Documents Upload / Download"
])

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
            sheets_client, _ = get_google_services()
            sheet = get_enquiry_sheet(sheets_client) if sheets_client else None
            if sheet:
                try:
                    sheet.append_row(row)
                    st.success("🎉 आपका आवेदन सफलतापूर्वक सबमिट हो गया है! हमारी टीम जल्द संपर्क करेगी।")
                except Exception as e:
                    st.error(f"❌ डेटा सेव करने में समस्या: {e}")
            else:
                st.info("आपका आवेदन रिकॉर्ड हो गया है। कृपया सीधे कॉल करें।")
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

    raw_key = st.secrets.get("GEMINI_API_KEY", "")
    api_key = raw_key.strip().replace("\n", "").replace("\r", "")

    if not api_key:
        st.error("⚠️ GEMINI_API_KEY Secrets में सेट नहीं है।")
        st.stop()

    if not api_key.isascii():
        st.error("⚠️ API Key में गैर-ASCII अक्षर हैं। Secrets में Key फिर से डालें।")
        st.stop()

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

# ==================== TAB 3: DOCUMENTS ====================
with tab3:
    st.subheader("📄 दस्तावेज़ / इमेज अपलोड करें (ग्राहक के लिए)")

    sheets_client, drive_service = get_google_services()

    # Folder test
    st.write(f"Folder ID: [{DRIVE_FOLDER_ID}]")
    st.write(f"Length: {len(DRIVE_FOLDER_ID)}")

    if drive_service:
        try:
            folder_info = drive_service.files().get(
                fileId=DRIVE_FOLDER_ID,
                fields="id, name",
                supportsAllDrives=True
            ).execute()
            st.success(f"✅ फ़ोल्डर मिल गया: **{folder_info['name']}**")
        except Exception as e:
            st.error(f"❌ फ़ोल्डर तक नहीं पहुँच सकते: {e}")
            st.stop()
    else:
        st.error("❌ Google Drive सेवा उपलब्ध नहीं है। कृपया Secrets जाँचें।")
        st.stop()

    # ग्राहक अपलोड सेक्शन
    uploaded_file = st.file_uploader(
        "अपना दस्तावेज़ या इमेज चुनें (PDF, JPG, PNG, DOC, XLS आदि)",
        type=["pdf", "jpg", "jpeg", "png", "doc", "docx", "xls", "xlsx"]
    )
    doc_type = st.selectbox(
        "दस्तावेज़ का प्रकार",
        ["Aadhaar Card", "PAN Card", "Driving License", "RC Book",
         "Vehicle Insurance", "Bank Statement", "Other"]
    )
    uploader_name = st.text_input("अपना नाम (वैकल्पिक)")

    if st.button("📤 Upload Document"):
        if not uploaded_file:
            st.error("⚠️ कृपया पहले फ़ाइल चुनें।")
        else:
            try:
                file_bytes = uploaded_file.read()
                file_name = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uploaded_file.name}"

                media = MediaIoBaseUpload(
                    io.BytesIO(file_bytes),
                    mimetype=uploaded_file.type or "application/octet-stream",
                    resumable=False
                )
                file_metadata = {
                    "name": file_name,
                    "parents": [DRIVE_FOLDER_ID]
                }
                uploaded = drive_service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields="id, webViewLink",
                    supportsAllDrives=True
                ).execute()

                file_id = uploaded.get("id")
                file_link = uploaded.get("webViewLink", "")

                # डेटा अब अलग शीट में सेव होगा
                sheet = get_documents_sheet(sheets_client) if sheets_client else None
                if sheet:
                    sheet.append_row([
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        uploader_name or "Anonymous",
                        doc_type,
                        uploaded_file.name,
                        file_id,
                        file_link
                    ])

                st.success("🎉 दस्तावेज़ सफलतापूर्वक अपलोड हो गया!")
            except Exception as e:
                st.error(f"❌ अपलोड में समस्या: {e}")

    st.markdown("---")
    st.subheader("🔒 ओनर लॉगिन (सिर्फ ओनर के लिए)")

    owner_user = st.text_input("Owner Username")
    owner_pass = st.text_input("Owner Password", type="password")

    if st.button("🔓 Login as Owner"):
        if owner_user == OWNER_USERNAME and owner_pass == OWNER_PASSWORD:
            st.session_state["owner_logged_in"] = True
            st.success("✅ ओनर लॉगिन सफल!")
        else:
            st.error("❌ गलत Username या Password")

    if st.session_state.get("owner_logged_in"):
        st.success("🔓 ओनर लॉगिन है — आप दस्तावेज़ डाउनलोड कर सकते हैं।")

        sheet = get_documents_sheet(sheets_client) if sheets_client else None
        if sheet:
            all_rows = sheet.get_all_values()
            if len(all_rows) > 1:
                doc_rows = [r for r in all_rows if len(r) >= 6 and r[4]]
                if doc_rows:
                    for row in doc_rows:
                        upload_date = row[0]
                        up_name = row[1]
                        doc_t = row[2]
                        orig_name = row[3]
                        file_id = row[4]

                        st.markdown(
                            f"**{orig_name}** — {doc_t} | अपलोडर: {up_name} | तिथि: {upload_date}"
                        )
                        try:
                            request = drive_service.files().get_media(fileId=file_id)
                            fh = io.BytesIO()
                            downloader = MediaIoBaseDownload(fh, request)
                            done = False
                            while not done:
                                _, done = downloader.next_chunk()
                            fh.seek(0)

                            st.download_button(
                                label=f"⬇️ Download {orig_name}",
                                data=fh.getvalue(),
                                file_name=orig_name,
                                mime="application/octet-stream",
                                key=file_id
                            )
                        except Exception as e:
                            st.error(f"डाउनलोड तैयार करने में समस्या: {e}")
                else:
                    st.info("अभी कोई दस्तावेज़ अपलोड नहीं हुआ है।")
            else:
                st.info("अभी कोई दस्तावेज़ अपलोड नहीं हुआ है।")
        else:
            st.warning("Google Sheet से कनेक्शन नहीं हो पाया।")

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