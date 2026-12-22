
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("data/soil_maize_data.csv")

# 1. Check rows and empty cells
print("Total rows:", len(df))
print("Empty cells:", df.isnull().sum().sum())

# 2. Calculate yield statistics
print("\nYield Statistics")
print("Mean:", df["yield_t_ha"].mean())
print("Median:", df["yield_t_ha"].median())
print("Lowest yield:", df["yield_t_ha"].min())
print("Highest yield:", df["yield_t_ha"].max())

# 3. Scatter chart
plt.scatter(df["organic_matter_pct"], df["yield_t_ha"])

plt.xlabel("Organic Matter (%)")
plt.ylabel("Maize Yield (tonnes/ha)")
plt.title("Organic Matter vs Maize Yield")
plt.savefig("outputs/figures/organic_matter_vs_yield.png")

plt.show()

# 4. Correlation
r_organic = df["organic_matter_pct"].corr(
    df["yield_t_ha"]
)

r_ph = df["soil_ph"].corr(
    df["yield_t_ha"]
)

print("\nCorrelation Results")
print("Organic Matter and Yield:", r_organic)
print("Soil pH and Yield:", r_ph)


# 5. Correlation inside each manure group

print("\nCorrelation Inside Each Manure Group")

for manure in ["Yes", "No"]:

    group = df[df["manure_used"] == manure]

    r = group["organic_matter_pct"].corr(
        group["yield_t_ha"]
    )

    print("\nManure used:", manure)
    print("Correlation:", round(r, 2))
    print("Number of fields:", len(group))
