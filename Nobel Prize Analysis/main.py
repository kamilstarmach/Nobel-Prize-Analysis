import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pathlib import Path

sns.set(style="whitegrid")

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv("data/nobel_prizes.csv")

print("=" * 60)
print("Nobel Prize Data Analysis")
print("=" * 60)

print(df.head())

# -----------------------------
# 1. Prizes per Year (Matplotlib)
# -----------------------------

year_counts = df["Year"].value_counts().sort_index()

plt.figure(figsize=(10,5))
plt.plot(year_counts.index, year_counts.values, marker="o")

plt.title("Nobel Prizes Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Prizes")

plt.tight_layout()
plt.savefig(OUTPUT / "prizes_by_year.png")
plt.close()

# -----------------------------
# 2. Category Distribution (Seaborn)
# -----------------------------

plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Category", order=df["Category"].value_counts().index)

plt.title("Nobel Prize Categories Distribution")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(OUTPUT / "category_distribution.png")
plt.close()

# -----------------------------
# 3. Gender Distribution (Seaborn)
# -----------------------------

plt.figure(figsize=(5,5))
sns.countplot(data=df, x="Gender")

plt.title("Gender Distribution of Nobel Laureates")

plt.tight_layout()
plt.savefig(OUTPUT / "gender_distribution.png")
plt.close()

# -----------------------------
# 4. Age Distribution (Seaborn)
# -----------------------------

plt.figure(figsize=(6,4))
sns.histplot(df["Age"], bins=10, kde=True)

plt.title("Age Distribution of Nobel Laureates")

plt.tight_layout()
plt.savefig(OUTPUT / "age_distribution.png")
plt.close()

# -----------------------------
# 5. Country Analysis (Plotly)
# -----------------------------

country_counts = df["Country"].value_counts().reset_index()
country_counts.columns = ["Country", "Count"]

fig1 = px.bar(
    country_counts,
    x="Country",
    y="Count",
    title="Nobel Prizes by Country"
)

fig1.write_html(OUTPUT / "country_distribution.html")

# -----------------------------
# 6. Interactive Timeline (Plotly)
# -----------------------------

fig2 = px.scatter(
    df,
    x="Year",
    y="Category",
    color="Country",
    size="Age",
    hover_name="Laureate",
    title="Interactive Nobel Prize Timeline"
)

fig2.write_html(OUTPUT / "interactive_timeline.html")

print("\nAnalysis complete. Outputs saved.")

