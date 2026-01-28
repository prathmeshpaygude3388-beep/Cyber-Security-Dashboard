import streamlit as st
import re
import hashlib
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import IsolationForest

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="AI Cyber Security Toolkit",
    page_icon="🛡️",
    layout="wide"
)

# ================= PREMIUM THEME =================
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.card {
    background-color: #161b22;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 0 15px rgba(0,0,0,0.4);
    margin-bottom: 20px;
}
.title {
    font-size: 28px;
    font-weight: bold;
}
.subtitle {
    color: #9ba3b4;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.title("🛡️ AI Security Toolkit")
page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🤖 Spam & Phishing Detection",
        "🔐 Password Strength",
        "🌐 URL Safety",
        "📁 File Integrity",
        "🧠 AI Anomaly Detection",
        "📊 Security Analytics",
        "📚 Cyber Awareness"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Premium AI + Cyber Security Project")

# =====================================================
# DASHBOARD
# =====================================================
if page == "🏠 Dashboard":
    st.markdown("<div class='card'><div class='title'>🛡️ AI Cyber Security Toolkit</div>"
                "<div class='subtitle'>Premium interactive security dashboard</div></div>",
                unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("<div class='card'>🤖<br><b>AI Phishing Detection</b><br>Text-based threat detection</div>",
                    unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='card'>🔐<br><b>Password Analyzer</b><br>Credential security check</div>",
                    unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='card'>🌐<br><b>URL Safety</b><br>Suspicious link detection</div>",
                    unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='card'>🧠<br><b>Anomaly Detection</b><br>AI behavior analysis</div>",
                    unsafe_allow_html=True)

# =====================================================
# SPAM & PHISHING (EXTENDED DATASET)
# =====================================================
elif page == "🤖 Spam & Phishing Detection":
    st.markdown("<div class='card'><div class='title'>🤖 AI Spam & Phishing Detection</div>"
                "<div class='subtitle'>Naive Bayes + TF-IDF</div></div>",
                unsafe_allow_html=True)

    spam_texts = [
        "Win a free iPhone now",
        "Congratulations you won a lottery",
        "Verify your bank account immediately",
        "Your account is suspended click here",
        "Urgent update required login now",
        "Claim your free gift card today",
        "Unusual login detected verify identity",
        "Reset your password immediately",
        "Earn money fast work from home",
        "Limited time offer act now",
        "Your payment failed update details",
        "Confirm your OTP to continue",
        "Click link to secure your account",
        "Bank alert suspicious activity detected"
    ]

    legit_texts = [
        "Meeting scheduled at 10 AM",
        "Project report submission tomorrow",
        "Your order has been delivered",
        "Invoice for last month attached",
        "Lecture notes uploaded today",
        "Team meeting postponed",
        "Can we discuss the assignment",
        "Happy birthday have a great day",
        "Your ticket booking is confirmed",
        "Reminder for tomorrow's class",
        "Payment received successfully",
        "Please review the attached document",
        "Dinner plan at 8 PM",
        "Your package is out for delivery"
    ]

    texts = spam_texts + legit_texts
    labels = [1]*len(spam_texts) + [0]*len(legit_texts)

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)

    model = MultinomialNB()
    model.fit(X, labels)

    msg = st.text_area("📩 Enter email or message")

    if st.button("Analyze Message"):
        if msg.strip() == "":
            st.warning("Please enter some text")
        else:
            pred = model.predict(vectorizer.transform([msg]))
            if pred[0] == 1:
                st.error("⚠ Spam / Phishing Detected")
            else:
                st.success("✔ Legitimate Message")

# =====================================================
# PASSWORD STRENGTH
# =====================================================
elif page == "🔐 Password Strength":
    st.markdown("<div class='card'><div class='title'>🔐 Password Strength Analyzer</div></div>",
                unsafe_allow_html=True)

    pwd = st.text_input("Enter password", type="password")

    def score(p):
        s = 0
        if len(p) >= 8: s += 1
        if re.search(r"[A-Z]", p): s += 1
        if re.search(r"[a-z]", p): s += 1
        if re.search(r"[0-9]", p): s += 1
        if re.search(r"[@$!%*?&#]", p): s += 1
        return s

    if pwd:
        s = score(pwd)
        if s <= 2:
            st.error("❌ Weak Password")
        elif s <= 4:
            st.warning("⚠ Medium Strength")
        else:
            st.success("✔ Strong Password")

# =====================================================
# URL SAFETY
# =====================================================
elif page == "🌐 URL Safety":
    st.markdown("<div class='card'><div class='title'>🌐 URL Safety Checker</div></div>",
                unsafe_allow_html=True)

    url = st.text_input("Enter URL")
    suspicious = ["@", "login", "verify", "secure", "bank", "update", "confirm"]

    if st.button("Check URL"):
        if url.strip() == "":
            st.warning("Please enter a URL")
        elif any(x in url.lower() for x in suspicious):
            st.error("⚠ Suspicious URL Detected")
        else:
            st.success("✔ URL Looks Safe")

# =====================================================
# FILE INTEGRITY
# =====================================================
elif page == "📁 File Integrity":
    st.markdown("<div class='card'><div class='title'>📁 File Integrity Checker</div></div>",
                unsafe_allow_html=True)

    f = st.file_uploader("Upload file")

    if f:
        h = hashlib.sha256(f.read()).hexdigest()
        st.success("SHA-256 Hash Generated")
        st.code(h)

# =====================================================
# AI ANOMALY DETECTION
# =====================================================
elif page == "🧠 AI Anomaly Detection":
    st.markdown("<div class='card'><div class='title'>🧠 AI Anomaly Detection</div>"
                "<div class='subtitle'>Isolation Forest (Behavior Analysis)</div></div>",
                unsafe_allow_html=True)

    packets = st.slider("Packets per second", 1, 500, 50)
    ports = st.slider("Number of unique ports accessed", 1, 100, 10)

    train_data = np.array([
        [20, 5], [30, 8], [40, 10],
        [25, 6], [35, 7], [45, 9], [50, 12]
    ])

    iso = IsolationForest(contamination=0.2)
    iso.fit(train_data)

    pred = iso.predict([[packets, ports]])

    if pred[0] == -1:
        st.error("⚠ Anomalous / Suspicious Behavior Detected")
    else:
        st.success("✔ Normal Activity Detected")

# =====================================================
# SECURITY ANALYTICS
# =====================================================
elif page == "📊 Security Analytics":
    st.markdown("<div class='card'><div class='title'>📊 Cyber Threat Analytics</div></div>",
                unsafe_allow_html=True)

    df = pd.DataFrame({
        "Threat": ["Phishing", "Malware", "Anomalies", "Weak Passwords", "Unsafe URLs"],
        "Incidents": [45, 30, 18, 22, 25]
    })

    st.bar_chart(df.set_index("Threat"))

# =====================================================
# AWARENESS
# =====================================================
elif page == "📚 Cyber Awareness":
    st.markdown("<div class='card'><div class='title'>📚 Cyber Security Awareness</div></div>",
                unsafe_allow_html=True)

    st.markdown("""
    ### Best Practices
    - Enable multi-factor authentication  
    - Never click unknown links  
    - Keep systems updated  
    - Monitor unusual behavior  

    **Cyber Security is not optional.**
    """)

# ================= FOOTER =================
st.markdown("---")
st.caption("🛡️ Premium AI Cyber Security Toolkit | Streamlit Deployment")
