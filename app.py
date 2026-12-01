
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page configuration
st.set_page_config(
    page_title="Books Analytics Dashboard",
    page_icon="📚",
    layout="wide"
)

# Custom heading
st.title("📚 Books Scraping & Analytics Dashboard")
st.caption("Web Scraping | Data Cleaning | Data Analysis")

# Load dataset
file_path = "dataset/cleaned_books_dataset.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    search = st.sidebar.text_input("Search Book")

    ratings = sorted(df["Rating"].dropna().unique())
    selected_ratings = st.sidebar.multiselect(
        "Select Rating",
        ratings,
        default=ratings
    )

    filtered_df = df[df["Rating"].isin(selected_ratings)]

    if search:
        filtered_df = filtered_df[
            filtered_df["Title"].str.contains(
                search, case=False, na=False
            )
        ]

    # KPI cards
    st.subheader("📊 Key Performance Indicators")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Books", len(df))
    c2.metric("Average Price", f"£{df['Price'].mean():.2f}")
    c3.metric("Highest Price", f"£{df['Price'].max():.2f}")
    c4.metric("Average Rating", f"{df['Rating'].mean():.2f}/5")

    st.divider()

    # Charts
    left, right = st.columns(2)

    with left:
        st.subheader("📈 Book Price Distribution")

        fig1 = px.histogram(
            df,
            x="Price",
            nbins=20,
            title="Distribution of Book Prices"
        )

        st.plotly_chart(fig1, use_container_width=True)

    with right:
        st.subheader("⭐ Rating Distribution")

        rating_data = (
            df["Rating"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        rating_data.columns = ["Rating", "Count"]

        fig2 = px.bar(
            rating_data,
            x="Rating",
            y="Count",
            title="Books by Rating"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # Dataset table
    st.subheader("📖 Book Dataset")

    st.write("Filtered Books:", len(filtered_df))

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    # Download button
    csv = filtered_df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Download Dataset CSV",
        data=csv,
        file_name="books_dataset.csv",
        mime="text/csv"
    )

else:
    st.error("Cleaned dataset not found!")
    st.info("Run python scraper.py and python data_cleaning.py first.")
