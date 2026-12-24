import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Zippto Night Owl", page_icon="🌙", layout="wide")

st.title("Zippto Night Owl Analytics")
st.caption("Night Delivery Business Performance")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "output")

summary = pd.read_csv(os.path.join(DATA_DIR, "dashboard_summary.csv"))
city = pd.read_csv(os.path.join(DATA_DIR, "city_analysis.csv"))
night_city = pd.read_csv(os.path.join(DATA_DIR, "night_city_contribution.csv"))

metrics = dict(zip(summary["metric"], summary["value"]))

c1, c2, c3, c4 = st.columns(4)

c1.metric("Delivered Orders", f'{metrics["Delivered Orders"]:,.0f}')
c2.metric("Night Orders", f'{metrics["Night Orders"]:,.0f}')
c3.metric("Night Order Share", f'{metrics["Night Order Share"]:.2f}%')
c4.metric("Night Repeat Rate", f'{metrics["Night Repeat Rate"]:.2f}%')

st.divider()

st.subheader("Day vs Night AOV")

aov = pd.DataFrame({
    "Category": ["Day", "Night"],
    "AOV": [metrics["Day AOV"], metrics["Night AOV"]]
})

fig1 = px.bar(aov, x="Category", y="AOV", title="Average Order Value")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("City-wise Net GMV")

fig2 = px.bar(city, x="city", y="net_gmv", title="Net GMV by City")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Night Contribution Margin per Order")

fig3 = px.bar(
    night_city,
    x="city",
    y="contribution_per_night_order",
    title="Night Contribution by City"
)
st.plotly_chart(fig3, use_container_width=True)

st.subheader("On-Time Delivery")

delivery = pd.DataFrame({
    "Category": ["Day", "Night"],
    "On-time Percentage": [
        metrics["Day On-Time %"],
        metrics["Night On-Time %"]
    ]
})

fig4 = px.bar(
    delivery,
    x="Category",
    y="On-time Percentage",
    title="On-Time Delivery Performance"
)
st.plotly_chart(fig4, use_container_width=True)

st.success("Dashboard loaded successfully!")