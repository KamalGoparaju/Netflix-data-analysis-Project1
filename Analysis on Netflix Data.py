#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Import Pandas for data manipulation and analysis
import pandas as pd

# Import Matplotlib's pyplot for creating static visualizations
import matplotlib.pyplot as plt

# Import Seaborn for advanced and aesthetically pleasing statistical plots
import seaborn as sns


# In[3]:


df = pd.read_csv('netflix_titles.csv')  # or appropriate filename
df.head()
df.info()


# In[4]:


# Handle missing values

# Fill missing 'country' with 'Unknown'
df['country'] = df['country'].fillna('Unknown')

# Fill missing 'rating' with 'Not Rated'
df['rating'] = df['rating'].fillna('Not Rated')

# Fill missing 'duration' with 'Unknown'
df['duration'] = df['duration'].fillna('Unknown')

# For 'director' and 'cast', keeping NaN may be better than filling with placeholders
# because we usually don't aggregate by these fields in high-level analysis.
# But if needed:
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')

# Convert 'date_added' to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Check final missing value count
df.isnull().sum()


# In[5]:


# Step 4: Exploratory Data Analysis (EDA)

# Import visualization style
sns.set(style="whitegrid")
plt.figure(figsize=(10,6))


# In[6]:


# 1. Count of Movies vs. TV Shows
plt.subplot(2, 2, 1)  # subplot in a 2x2 grid, position 1
sns.countplot(x='type', data=df, palette='Set2')
plt.title('Count of Movies vs TV Shows')
plt.xlabel('Content Type')
plt.ylabel('Count')


# In[33]:


# 2. Number of content additions over the years
plt.subplot(1, 1, 1)
df['release_year'].value_counts().sort_index(ascending=True).plot(kind='bar', color='skyblue')
plt.title('Content Released by Year')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')


# In[15]:


# 3. Top 10 Genres (listed_in column)
plt.subplot(2, 2, 3)
# Split genres, count frequency
genre_series = df['listed_in'].str.split(',').explode().str.strip()
top_genres = genre_series.value_counts().head(10)
sns.barplot(y=top_genres.index, x=top_genres.values, palette='viridis')
plt.title('Top 10 Genres')
plt.xlabel('Number of Titles')
plt.ylabel('Genre')


# In[20]:


# 4. Ratings distribution
plt.subplot(1, 1, 1)
sns.countplot(y='rating', data=df, order=df['rating'].value_counts().index, palette='pastel')
plt.title('Ratings Distribution')
plt.xlabel('Count')
plt.ylabel('Rating')

plt.tight_layout()
plt.show()


# In[21]:


# Additional EDA: More Netflix Insights

plt.figure(figsize=(14,10))

# 1. Top 10 Countries Producing Netflix Content
plt.subplot(2, 2, 1)
country_series = df['country'].str.split(',').explode().str.strip()
top_countries = country_series.value_counts().head(10)
sns.barplot(y=top_countries.index, x=top_countries.values, palette='coolwarm')
plt.title('Top 10 Countries Producing Content')
plt.xlabel('Number of Titles')
plt.ylabel('Country')


# In[24]:


# 2. Trend of Content Added to Netflix Over Time
plt.subplot(2, 1, 1)
df['year_added'] = df['date_added'].dt.year
year_added_count = df.groupby('year_added')['show_id'].count()
year_added_count.plot(kind='line', marker='o', color='green')
plt.title('Content Added to Netflix Over Time')
plt.xlabel('Year Added')
plt.ylabel('Number of Titles')


# In[31]:


# 3. Heatmap of Genres vs. Content Type
#plt.subplot(1, 1, 1)
genre_df = df.copy()
genre_df['genre'] = df['listed_in'].str.split(',').str[0]  # Take first listed genre
genre_type_counts = pd.crosstab(genre_df['genre'], genre_df['type'])
sns.heatmap(genre_type_counts, annot=True, fmt='d', cmap='YlGnBu')
plt.title('Genres vs Content Type')
plt.xlabel('Content Type')
plt.ylabel('Genre')


# In[32]:


#TV Shows vs Movies Distribution (Donut/Pie):
type_counts = df['type'].value_counts()

type_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Movies vs TV Shows')
plt.ylabel('')
plt.show()


# In[34]:


# Step 5: Insights & Conclusion
# -----------------------------

print("\n--- Insights & Conclusion ---\n")
print("1. Movies dominate Netflix's catalog, but TV shows are growing steadily.")
print("2. Most content is from 2015 onwards, showing a focus on recent releases.")
print("3. Popular genres include International Movies, Dramas, and Comedies.")
print("4. The United States leads in content production, followed by India and the UK.")
print("5. Ratings like TV-MA, TV-14, and TV-PG are most common, covering varied audiences.")
print("6. Netflix's library grew rapidly between 2015 and 2019, with a dip post-2020 due to COVID-19.")
print("7. Certain genres (e.g., Kids' TV) exist almost entirely as TV shows, while others are mostly movies.")


# In[ ]:




