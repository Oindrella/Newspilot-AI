import json
import streamlit as st
from newspilot.db import get_articles, get_daily_briefing, get_updates, init_db, stats
from newspilot.collector import collect_once

st.set_page_config(page_title="NewsPilot AI",page_icon="📰",layout="wide")
init_db()
st.title("📰 NewsPilot AI")
st.caption("Your personal business-news intelligence agent")
with st.sidebar:
    st.header("Controls")
    if st.button("↻ Fetch latest news",use_container_width=True):
        with st.spinner("Fetching, researching and analysing feeds..."):
            result = collect_once(send_notifications=True)
        st.success(f"Added {result['inserted']} new stories; found {result['updates']} follow-up developments.")
        if result["errors"]: st.warning("\n".join(result["errors"]))
    st.info("Run `python worker.py` in a separate terminal for background desktop alerts.")
    priority = st.selectbox("Priority filter",["All","Critical","High","Medium","Low"])
    st.caption("Add an API key to .env for LLM-powered analysis.")
s = stats()
a,b,c = st.columns(3)
a.metric("Stories collected",s["total"]); b.metric("High / critical",s["high"]); c.metric("Added today",s["today"])
st.subheader("Today's briefing")
briefing = get_daily_briefing()
if not briefing:
    st.info("Your briefing will appear here after stories are collected.")
for item in briefing[:5]:
    with st.container(border=True):
        st.markdown(f"**{item['priority']} · {item['category']} · {item['source']}**")
        st.markdown(f"[{item['title']}]({item['link']})")
        st.write(item["summary"] or "No summary available.")
        if item["impact"]:
            st.caption("Why it matters: " + item["impact"])
        sectors = json.loads(item.get("sectors") or "[]")
        if sectors:
            st.caption("Potentially affected: " + ", ".join(sectors))
        updates = get_updates(item["guid"], limit=3)
        if updates:
            st.caption("Latest follow-up developments")
            for update in updates:
                st.markdown(f"- [{update['update_title']}]({update['update_link']}) · {update['source']}")
st.subheader("Business news feed")
articles = get_articles(200,priority)
if not articles: st.info("No stories yet. Click Fetch latest news.")
for item in articles:
    p = item["priority"] or "Low"
    emoji = {"Critical":"🔴","High":"🟠","Medium":"🟡","Low":"⚪"}.get(p,"⚪")
    with st.container(border=True):
        st.markdown(f"**{emoji} {p} · {item['category']} · {item['source']}**")
        st.markdown("### "+item["title"])
        if item["published"]: st.caption(item["published"])
        st.write(item["summary"] or "No summary available.")
        if item["impact"]: st.caption("Why it matters: "+item["impact"])
        sectors = json.loads(item.get("sectors") or "[]")
        if sectors: st.caption("Potentially affected: " + ", ".join(sectors))
        st.markdown(f"[Read original article]({item['link']})")
        research = json.loads(item.get("research") or "[]")
        updates = get_updates(item["guid"], limit=5)
        if research or updates:
            with st.expander(f"Research and follow-ups ({len(research)} sources, {len(updates)} updates)"):
                for result in research:
                    st.markdown(f"- [{result['title']}]({result['link']}) · {result['source']}")
                    if result.get("summary"): st.caption(result["summary"])
                for update in updates:
                    st.markdown(f"- Follow-up: [{update['update_title']}]({update['update_link']}) · {update['source']}")
                    if update.get("summary"): st.caption(update["summary"])
        st.caption(f"Agent decision: {item['decision']} · Desktop alert sent: {'Yes' if item['notified'] else 'No'}")
st.divider()
st.caption("Prototype: verify important information in the original article. Not investment advice.")
