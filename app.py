import pandas as pd
import plotly.express as px
import streamlit as st
from src.analyse import calculate_metrics, summarise

st.set_page_config(page_title="LinkedIn Revenue Intelligence", layout="wide")
st.title("Exadel LinkedIn Revenue Intelligence")
st.caption("Upload authorised LinkedIn Page Analytics data. Public examples are illustrative and do not provide full funnel metrics.")

uploaded = st.file_uploader("Upload LinkedIn post data (CSV)", type="csv")
if uploaded is None:
    st.info("Use data/linkedin_posts_template.csv to see the required columns.")
    st.stop()

df = pd.read_csv(uploaded)
metrics = calculate_metrics(df)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Impressions", f"{metrics['impressions'].sum():,.0f}")
c2.metric("Clicks", f"{metrics['clicks'].sum():,.0f}")
c3.metric("Meetings", f"{metrics['meetings'].sum():,.0f}")
c4.metric("Pipeline", f"£{metrics['pipeline_value_gbp'].sum():,.0f}")

dimension = st.selectbox("Analyse by", [c for c in ["topic", "format", "industry", "buyer_persona", "funnel_stage", "cta_type"] if c in df.columns])
summary = summarise(df, dimension)
st.dataframe(summary, use_container_width=True)
st.plotly_chart(px.bar(summary, x=dimension, y="engagement_rate", title="Engagement rate by segment"), use_container_width=True)
st.plotly_chart(px.scatter(metrics, x="ctr", y="pipeline_value_gbp", color=dimension, hover_data=["post_id"], title="Click-through rate vs pipeline"), use_container_width=True)
