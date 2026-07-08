import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Display first 5 rows
print(df.head())

# Dataset Information
df.info()

# Shape
print(df.shape)

# Missing Values
print(df.isnull().sum())

# Duplicate Rows
print(df.duplicated().sum())

# -----------------------------
# Data Cleaning
# -----------------------------

# -----------------------------
# Data Cleaning
# -----------------------------

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

df = df.dropna(subset=["date_added"])

# Remove spaces from dates
df["date_added"] = df["date_added"].str.strip()

# Convert to datetime
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

print("\nInvalid Dates:")
print(df["date_added"].isnull().sum())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("cleaned_netflix.csv", index=False)

print("\nCleaned dataset saved successfully!")
# -----------------------------
# Movies vs TV Shows
# -----------------------------

print("\nMovies vs TV Shows:")
print(df["type"].value_counts())

plt.figure(figsize=(6,4))

sns.countplot(x="type", data=df)

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("charts/movies_vs_tvshows.png")

plt.show()
# -----------------------------
# Top 10 Countries
# -----------------------------

top_country = df["country"].value_counts().head(10)

print("\nTop 10 Countries:")
print(top_country)

plt.figure(figsize=(10,6))

top_country.plot(kind="bar", color="skyblue")

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_countries.png")

plt.show()
# -----------------------------
# Ratings Distribution
# -----------------------------

plt.figure(figsize=(10,6))

sns.countplot(
    y="rating",
    data=df,
    order=df["rating"].value_counts().index
)

plt.title("Netflix Content Ratings")
plt.xlabel("Count")
plt.ylabel("Rating")

plt.tight_layout()

plt.savefig("charts/ratings.png")

plt.show()
# -----------------------------
# Release Year Analysis
# -----------------------------

release = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12,6))

plt.plot(release.index, release.values, marker="o")

plt.title("Netflix Content Released by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/release_year.png")

plt.show()
# -----------------------------
# Top 10 Directors
# -----------------------------

top_directors = df["director"].value_counts().head(10)

plt.figure(figsize=(10,6))

top_directors.plot(kind="bar", color="orange")

plt.title("Top 10 Directors on Netflix")
plt.xlabel("Director")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_directors.png")

plt.show()
# -----------------------------
# Top Genres
# -----------------------------

genres = (
    df["listed_in"]
    .str.split(", ")
    .explode()
)

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(10,6))

top_genres.plot(kind="bar", color="green")

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_genres.png")

plt.show()
# -----------------------------
# Content Added by Year
# -----------------------------

added_year = df["date_added"].dt.year.value_counts().sort_index()

plt.figure(figsize=(12,6))

plt.plot(added_year.index, added_year.values, marker="o")

plt.title("Content Added to Netflix by Year")
plt.xlabel("Year")
plt.ylabel("Titles Added")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/content_added_year.png")

plt.show()
# -----------------------------
# Movie Duration Distribution
# -----------------------------

movies = df[df["type"] == "Movie"].copy()

movies["duration"] = (
    movies["duration"]
    .str.replace(" min", "", regex=False)
)

movies["duration"] = pd.to_numeric(
    movies["duration"],
    errors="coerce"
)

plt.figure(figsize=(10,6))

plt.hist(movies["duration"].dropna(), bins=20)

plt.title("Movie Duration Distribution")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")

plt.tight_layout()

plt.savefig("charts/movie_duration.png")

plt.show()
