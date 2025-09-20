# analysis.ipynb

# ------------------------------
# 1. Import Libraries
# ------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# ------------------------------
# 2. Load the Dataset
# ------------------------------
# Adjust path if needed
file_path = "metadata.csv"
df = pd.read_csv(file_path)

# Preview
print(df.shape)
print(df.info())
df.head()

# ------------------------------
# 3. Data Cleaning
# ------------------------------
# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract publication year
df['year'] = df['publish_time'].dt.year

# Handle missing values (drop rows missing title/journal)
df = df.dropna(subset=['title', 'journal'])

# ------------------------------
# 4. Analysis & Visualizations
# ------------------------------

## 4.1 Publications by Year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values, color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

## 4.2 Top Journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(y=top_journals.index, x=top_journals.values, color="lightgreen")
plt.title("Top 10 Journals")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()

## 4.3 Word Cloud of Titles
text = " ".join(df['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.figure(figsize=(12,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.show()

## 4.4 Distribution by Source
source_counts = df['source_x'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(y=source_counts.index, x=source_counts.values, color="salmon")
plt.title("Top Sources of Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Source")
plt.show()
