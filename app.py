import streamlit as st
import pandas as pd

# --------------------- Backend --------------------- #
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("fraud_dataset.csv")
        return df
    except FileNotFoundError:
        st.error("Dataset 'fraud_dataset.csv' not found!")
        return pd.DataFrame()  # empty DataFrame

df = load_data()

# --------------------- Frontend CSS --------------------- #
st.markdown(
    """
    <style>
    /* Page style */
    .stApp {
        background-color: #f5f7fa;
        color: #333333;
        font-family: 'Segoe UI', sans-serif;
    }
    /* Card style */
    .user-card {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    /* Risk badges */
    .low-risk {
        color: #155724;
        background-color: #d4edda;
        padding: 5px 10px;
        border-radius: 8px;
        font-weight: bold;
    }
    .medium-risk {
        color: #856404;
        background-color: #fff3cd;
        padding: 5px 10px;
        border-radius: 8px;
        font-weight: bold;
    }
    .high-risk {
        color: #721c24;
        background-color: #f8d7da;
        padding: 5px 10px;
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------- App Header --------------------- #
st.set_page_config(page_title="IntelliGuard - Fraud Detection", layout="centered")
st.title("🛡️ IntelliGuard – A Smart AI Framework for Securing Digital Payments")
st.markdown("Check if a UPI ID or mobile number is safe or flagged as spam/fraud.")

# --------------------- Input Section --------------------- #
st.subheader("🔍 Enter Mobile / UPI Number")
user_input = st.text_input("Mobile Number / UPI ID:")

# --------------------- Backend Processing --------------------- #
if user_input:
    if df.empty:
        st.warning("No dataset available to search.")
    else:
        # Search by mobile number column
        user = df[df['mobile_number'].astype(str) == user_input] if 'mobile_number' in df.columns else pd.DataFrame()
        
        if user.empty:
            st.info("No record found for this number.")
        else:
            user = user.iloc[0]  # Take first matching user
            st.success("✅ User Found!")
            
            # Frontend card for user info
            st.markdown('<div class="user-card">', unsafe_allow_html=True)
            st.subheader("User Details")
            for col in user.index:
                st.write(f"**{col.replace('_',' ').title()}:** {user.get(col, 'N/A')}")

            # Spam/Fraud Risk Badge
            spam_reports = user.get('spam_reports', None)
            fraud_score = user.get('fraud_score', None)

            if spam_reports is not None and int(spam_reports) > 0:
                st.markdown(f'<span class="medium-risk">⚠️ Spam Reports: {spam_reports}</span>', unsafe_allow_html=True)

            if fraud_score is not None:
                fraud_score = int(fraud_score)
                if fraud_score > 70:
                    st.markdown(f'<span class="high-risk">🚨 Fraud Risk Score: {fraud_score} (High Risk)</span>', unsafe_allow_html=True)
                elif fraud_score > 40:
                    st.markdown(f'<span class="medium-risk">⚠️ Fraud Risk Score: {fraud_score} (Medium Risk)</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span class="low-risk">✅ Fraud Risk Score: {fraud_score} (Low Risk)</span>', unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

# --------------------- Show Dataset Option --------------------- #
if st.checkbox("📊 Show full dataset"):
    st.dataframe(df)
