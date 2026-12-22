
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("data/soil_maize_data.csv")

# 5 and 6. Pivot table of mean yield and number of fields

pivot = df.pivot_table(
    index=["slope", "manure_used", "legume_rotation"],
    values="yield_t_ha",
    aggfunc=["mean", "count"]
)

print("Pivot Table")
print(pivot.round(3))


# 7. Compare manure use inside each slope group

comparison = df.groupby(
    ["slope", "manure_used"]
)["yield_t_ha"].agg(["mean", "count"])

print("\nManure Comparison by Slope")
print(comparison.round(3))

pivot.to_csv("outputs/tables/pivot_table.csv")
comparison.to_csv("outputs/tables/manure_comparison.csv")

# 8. Bar chart: Manure comparison by slope

comparison = df.groupby(
    ["slope", "manure_used"]
)["yield_t_ha"].mean().unstack()

comparison.plot(kind="bar")

plt.xlabel("Slope")
plt.ylabel("Average Maize Yield (tonnes/ha)")
plt.title("Maize Yield Comparison by Manure Use")
plt.legend(title="Manure Used")
plt.xticks(rotation=0)

plt.savefig("outputs/figures/manure_comparison_by_slope.png")

plt.show()