# app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("metadata.csv")

df = load_data()
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# ------------------------------
# App Layout
# ------------------------------
st.title("📊 CORD-19 Data Explorer")
st.write("Exploring COVID-19 research metadata")

# Show sample
st.subheader("Sample Data")
st.write(df.head())

# Year Range Filter
min_year = int(df['year'].min()) if df['year'].notnull().any() else 2019
max_year = int(df['year'].max()) if df['year'].notnull().any() else 2023
year_range = st.slider("Select Year Range", min_year, max_year, (2020, 2021))

filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# ------------------------------
# Visualizations
# ------------------------------

# Publications by Year
st.subheader("Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax, color="skyblue")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax, color="lightgreen")
ax.set_title("Top Journals")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Titles")
text = " ".join(filtered['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Sources
st.subheader("Top Sources")
source_counts = filtered['source_x'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=source_counts.index, x=source_counts.values, ax=ax, color="salmon")
ax.set_title("Top Sources")
st.pyplot(fig)
