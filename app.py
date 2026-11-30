from pathlib import Path
import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "web_traffic.csv"

st.set_page_config(page_title="Web Traffic Analytics", page_icon="📊", layout="wide")
st.title("📊 Web Traffic Analytics Dashboard")
st.caption("Explore visitor activity, engagement, traffic sources, and user journeys.")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["timestamp"])

df = load_data()
sources = ["All"] + sorted(df["source"].dropna().unique().tolist())
devices = ["All"] + sorted(df["device"].dropna().unique().tolist())

left, right = st.columns(2)
with left:
    selected_source = st.selectbox("Traffic source", sources)
with right:
    selected_device = st.selectbox("Device", devices)

filtered = df.copy()
if selected_source != "All":
    filtered = filtered[filtered["source"] == selected_source]
if selected_device != "All":
    filtered = filtered[filtered["device"] == selected_device]

if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()

sessions = filtered.groupby("session_id")
session_pages = sessions["page"].nunique()
session_duration = sessions["duration_seconds"].sum()
session_count = filtered["session_id"].nunique()
bounce_count = int((session_pages == 1).sum())
converted = int(sessions["converted"].max().sum())
page_views = int((filtered["event_type"] == "page_view").sum())

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Page views", f"{page_views:,}")
k2.metric("Unique visitors", f"{filtered['user_id'].nunique():,}")
k3.metric("Sessions", f"{session_count:,}")
k4.metric("Avg. session duration", f"{session_duration / max(session_count, 1):.0f} sec")
k5.metric("Bounce rate", f"{100 * bounce_count / max(session_count, 1):.1f}%")

st.subheader("Page performance")
page_views_by_page = filtered[filtered["event_type"] == "page_view"]["page"].value_counts()
st.bar_chart(page_views_by_page)

c1, c2 = st.columns(2)
with c1:
    st.subheader("Sessions by traffic source")
    st.bar_chart(filtered.groupby("source")["session_id"].nunique())
with c2:
    st.subheader("Sessions by device")
    st.bar_chart(filtered.groupby("device")["session_id"].nunique())

st.subheader("Common exit pages")
last_events = filtered.sort_values("timestamp").groupby("session_id").tail(1)
st.bar_chart(last_events["page"].value_counts())

st.subheader("Example user journeys")
journeys = (
    filtered.sort_values("timestamp")
    .groupby("session_id")["page"]
    .apply(lambda pages: " → ".join(pages.astype(str)))
    .rename("Journey")
    .reset_index()
)
st.dataframe(journeys, use_container_width=True, hide_index=True)

st.subheader("Conversion summary")
st.write(f"Converted sessions: **{converted}**")
st.write(f"Conversion rate: **{100 * converted / max(session_count, 1):.1f}%**")
st.caption("Practice dataset only: all records are synthetic and do not represent real website visitors.")
