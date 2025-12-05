
import streamlit as st
import pandas as pd

from data_fetchers.instagram_client import load_instagram_posts
from data_fetchers.tiktok_client import load_tiktok_posts
from scoring import score_post
from nlp_analysis import generate_reply
from utils.logging_utils import log_reply, ensure_reply_log

st.set_page_config(page_title="SoundReach AI", layout="wide")

st.title("🎵 SoundReach AI – Artist Promotion Assistant")

# Load data once
insta = load_instagram_posts()
tiktok = load_tiktok_posts()

tabs = st.tabs([
    "Live Monitor",
    "Opportunity Scoring",
    "AI Suggestions",
    "Approval Queue",
    "Analytics"
])

# ------------ TAB 1: LIVE MONITOR -----------------
with tabs[0]:
    st.header("Live Feed Monitoring (Mock Data)")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Instagram Posts")
        st.dataframe(insta)

    with col2:
        st.subheader("TikTok Posts")
        st.dataframe(tiktok)

# Prepare combined posts
all_posts = None
if not insta.empty or not tiktok.empty:
    all_posts = pd.concat([insta, tiktok], ignore_index=True)
    all_posts["opportunity_score"] = all_posts.apply(score_post, axis=1)
    ranked = all_posts.sort_values("opportunity_score", ascending=False)
else:
    ranked = pd.DataFrame()

# ------------ TAB 2: OPPORTUNITY SCORING ----------
with tabs[1]:
    st.header("Ranked Engagement Opportunities")

    if ranked.empty:
        st.info("No posts available.")
    else:
        st.dataframe(
            ranked[
                ["platform", "user", "text", "likes",
                 "comments", "sentiment", "opportunity_score"]
            ]
        )

# ------------ TAB 3: AI SUGGESTIONS ----------------
with tabs[2]:
    st.header("AI-Generated Reply Suggestions")

    if ranked.empty:
        st.info("No ranked posts to generate suggestions for.")
    else:
        idx = st.selectbox("Select a post", ranked.index)
        post = ranked.loc[idx]

        st.write("**Platform:**", post["platform"])
        st.write("**User:**", post["user"])
        st.write("**Post Content:**")
        st.write(post["text"])

        suggestion = generate_reply(post["text"])

        st.write("**Suggested Reply:**")
        st.info(suggestion)

# ------------ TAB 4: APPROVAL QUEUE ----------------
with tabs[3]:
    st.header("Approve or Edit Replies")
    ensure_reply_log("data/reply_log.csv")

    if ranked.empty:
        st.info("No ranked posts to approve replies for.")
    else:
        idx = st.selectbox("Choose a post to approve", ranked.index)
        post = ranked.loc[idx]
        suggestion = generate_reply(post["text"])

        st.write("**Original Post:**")
        st.write(post["text"])

        edited = st.text_area("Reply (edit as needed)", suggestion, height=100)

        if st.button("Approve Reply"):
            log_reply("data/reply_log.csv", post["platform"], post["user"], post["text"], edited)
            st.success("Reply approved and logged!")

# ------------ TAB 5: ANALYTICS ---------------------
with tabs[4]:
    st.header("Analytics Dashboard")

    ensure_reply_log("data/reply_log.csv")
    try:
        logs = pd.read_csv("data/reply_log.csv")
    except Exception:
        logs = pd.DataFrame(columns=["platform", "user", "post_text", "approved_reply", "timestamp"])

    st.subheader("Approved Replies")
    st.dataframe(logs)

    st.subheader("Summary Statistics")
    if not logs.empty:
        st.write("Total approved replies:", len(logs))
        by_platform = logs.groupby("platform").size().rename("count").reset_index()
        st.write("Replies by platform:")
        st.dataframe(by_platform)
    else:
        st.info("No replies logged yet.")
