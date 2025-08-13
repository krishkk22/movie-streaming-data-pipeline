import pandas as pd
import sqlalchemy
import seaborn as sns
import matplotlib.pyplot as plt

# URL encode @ as %40
password = "Cuckoo2%4022"

engine = sqlalchemy.create_engine(f"mysql+pymysql://root:{password}@localhost/moviestream")

# Fetch data
df = pd.read_sql("SELECT * FROM recommendations;", engine)
print(df.head())

# Segment distribution plot
sns.countplot(x='segment', data=df)
plt.title("User Segments Distribution")
plt.show()

# Recommendation types plot
sns.countplot(y='recommendation', data=df)
plt.title("Recommendation Types")
plt.show()
