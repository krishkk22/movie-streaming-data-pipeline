import pandas as pd
import sqlalchemy
import seaborn as sns
import matplotlib.pyplot as plt

# ===== Database Connection =====
# Encode @ as %40 in password
password = "Cuckoo2%4022"
engine = sqlalchemy.create_engine(f"mysql+pymysql://root:{password}@localhost/moviestream")

# ===== Fetch Data =====
df = pd.read_sql("SELECT * FROM recommendations;", engine)
print("Data from Recommendations View:")
print(df.head())

# ===== 1. User Segments Distribution =====
plt.figure(figsize=(6,4))
sns.countplot(x='segment', data=df, palette='viridis')
plt.title("User Segments Distribution")
plt.xlabel("Segment")
plt.ylabel("Count of Users")
plt.tight_layout()
plt.show()

# ===== 2. Recommendation Types Count =====
plt.figure(figsize=(6,4))
sns.countplot(y='recommendation', data=df, palette='plasma')
plt.title("Recommendation Types")
plt.xlabel("Number of Users")
plt.ylabel("Recommendation")
plt.tight_layout()
plt.show()

# ===== 3. Genre Preference by Segment =====
genre_query = """
SELECT s.segment, w.genre, COUNT(*) as count
FROM user_segments s
JOIN watch_history w ON s.user_id = w.user_id
GROUP BY s.segment, w.genre;
"""
genre_df = pd.read_sql(genre_query, engine)

plt.figure(figsize=(8,5))
sns.barplot(x='count', y='genre', hue='segment', data=genre_df, palette='Set2')
plt.title("Genre Preference by Segment")
plt.xlabel("Number of Watches")
plt.ylabel("Genre")
plt.legend(title='Segment')
plt.tight_layout()
plt.show()
