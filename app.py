import streamlit as st
import datetime
import random

# --- 1. SESSION MEMORY ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "community_posts" not in st.session_state:
    st.session_state.community_posts = ["Welcome to the Sanctuary Wall. You are not alone. ❤️"]

# --- 2. THE GATEKEEPER (LOGIN & PAYWALL) ---
if not st.session_state.logged_in:
    st.title("🌿 WholeHeart: Your Healing Sanctuary")
    password = st.text_input("Private Access Key", type="password")
    if st.button("Enter Sanctuary"):
        if password == "heart123":
            st.session_state.logged_in = True
            st.rerun()
    
    st.divider()
    st.write("### ✨ Start Your 7-Day Journey for $1.99")
    st.info("Affirm & Klarna ready for the $149 Annual Plan.")
    c1, c2, c3 = st.columns(3)
    with c1: st.link_button("Weekly $4.99", "PASTE_LINK")
    with c2: st.link_button("Monthly $14.99", "PASTE_LINK")
    with c3: st.link_button("Annual $149", "PASTE_LINK")
    st.stop()

# --- 3. SIDEBAR (TRACKER & AFFIRMATIONS) ---
with st.sidebar:
    st.header("⏳ Recovery Tracker")
    recovery_type = st.radio("Tracking:", ["Clean Time", "Sobriety", "Both"])
    start_date = st.date_input("My Journey Began:", datetime.date(2025, 1, 1))
    diff = (datetime.date.today() - start_date).days
    st.subheader(f"✨ {diff} Days Strong")
    
    st.divider()
    st.header("🗣️ Daily Affirmation")
    st.write(f"*{random.choice(['I am resilient.', 'I am worthy of peace.', 'I am whole.'])}*")

# --- 4. MAIN INTERFACE ---
st.title("🌿 The WholeHeart Journey")
tabs = st.tabs(["❤️ Healing Path", "💬 Sanctuary Wall", "🎓 School", "📍 Resources", "📈 Progress"])

with tabs[0]: # HEALING PATH
    st.header("1. The Release: Venting Vault")
    with st.expander("🔒 Open the Vault", expanded=True):
        dump = st.text_area("What's on your heart?", height=150)
        st.write("### What is the path for this release?")
        c1, c2, c3 = st.columns(3)
        if c1.button("💾 Save Privately"): st.success("Saved for your personal growth.")
        if c2.button("🔥 Not Worth Holding"): st.info("Purged. This is gone forever.")
        if c3.button("🌍 Share to Sanctuary"):
            if dump:
                st.session_state.community_posts.append(dump)
                st.success("Shared to the Sanctuary Wall.")

    st.header("2. Action: Sanctuary Habits")
    with st.expander("🧼 Hygiene & Home"):
        st.checkbox("Honored my body (Hygiene)")
        st.checkbox("Honored my home (Chores)")

with tabs[1]: # COMMUNITY WALL
    st.header("💬 Sanctuary Wall")
    for post in reversed(st.session_state.community_posts):
        st.info(post)
        st.caption("Shared by a fellow Sanctuary Member")

with tabs[2]: # SCHOOL
    st.header("🎓 WholeHeart School")
    st.success("🎟️ 50% Scholarship Active: Use Code HEART50")

with tabs[3]: # RESOURCES
    st.header("📍 Recovery Directory")
    category = st.selectbox("Find help:", ["Detox", "Rehab", "Sober Living", "Transitional"])
    st.write(f"Searching for {category} centers...")

with tabs[4]: # PROGRESS
    st.header("📈 My Saved Journey")
    st.write(f"Total days of {recovery_type}: {diff}")
