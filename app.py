import streamlit as st
import feedparser
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

# ----------------------------
# Fetch papers from arXiv
# ----------------------------
def fetch_arxiv(query, max_results=50):
    base_url = "http://export.arxiv.org/api/query?"
    search_query = f"search_query=all:{query}&start=0&max_results={max_results}&sortBy=submittedDate&sortOrder=descending"
    feed = feedparser.parse(base_url + search_query)

    papers = []
    for entry in feed.entries:
        published = datetime.strptime(entry.published, "%Y-%m-%dT%H:%M:%SZ")
        papers.append({
            "title": entry.title,
            "published": published.date(),
            "link": entry.link
        })

    return pd.DataFrame(papers)

# ----------------------------
# Streamlit UI
# ----------------------------
st.title("Scientific Trend Dashboard")

keyword = st.text_input("Search keyword:", "computational")
num_results = st.slider("Number of papers:", 10, 200, 50)

if st.button("Fetch Papers"):

    df = fetch_arxiv(keyword, num_results)

    if df.empty:
        st.warning("No papers found.")
    else:
        st.success(f"Found {len(df)} papers")

        # ----------------------------
        # Show table
        # ----------------------------
        st.subheader("Recent Papers")
        st.dataframe(df)

        # ----------------------------
        # Trend by day
        # ----------------------------
        st.subheader("Publication Trend")

        trend = df.groupby("published").size()
        trend = trend.sort_index()

        fig, ax = plt.subplots()
        ax.plot(trend.index, trend.values)
        ax.set_xlabel("Date")
        ax.set_ylabel("Number of Papers")
        ax.set_title("Daily Publication Count")

        st.pyplot(fig)