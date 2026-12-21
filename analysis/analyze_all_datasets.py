
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project folders
BASE_FOLDER = Path(__file__).resolve().parent.parent
DATA_FOLDER = BASE_FOLDER / "data"
TABLE_FOLDER = BASE_FOLDER / "outputs" / "tables"
FIGURE_FOLDER = BASE_FOLDER / "outputs" / "figures"

TABLE_FOLDER.mkdir(parents=True, exist_ok=True)
FIGURE_FOLDER.mkdir(parents=True, exist_ok=True)

# Read CSV files
soil = pd.read_csv(DATA_FOLDER / "soil_test_results.csv")
fertilizer = pd.read_csv(DATA_FOLDER / "fertilizer_manure_application.csv")
yield_data = pd.read_csv(DATA_FOLDER / "maize_yield_records.csv")
farm = pd.read_csv(DATA_FOLDER / "maize_farm_information.csv")
conservation = pd.read_csv(DATA_FOLDER / "soil_conservation_practices.csv")
rotation = pd.read_csv(DATA_FOLDER / "crop_rotation_organic_inputs.csv")
knowledge = pd.read_csv(DATA_FOLDER / "farmer_soil_knowledge.csv")
costs = pd.read_csv(DATA_FOLDER / "soil_fertility_management_costs.csv")

print("All 8 datasets loaded successfully.")

# 1. Data status summary
datasets = {
    "Soil test results": soil,
    "Fertilizer and manure": fertilizer,
    "Maize yield": yield_data,
    "Farm information": farm,
    "Soil conservation": conservation,
    "Crop rotation": rotation,
    "Farmer knowledge": knowledge,
    "Management costs": costs
}

status_rows = []

for name, data in datasets.items():
    status_rows.append({
        "dataset": name,
        "number_of_records": len(data),
        "data_status": ", ".join(data["data_status"].dropna().unique())
    })

status_summary = pd.DataFrame(status_rows)
status_summary.to_csv(
    TABLE_FOLDER / "dataset_status_summary.csv", index=False
)

# 2. Soil test analysis
soil_columns = [
    "pH",
    "organic_matter_pct",
    "total_N_pct",
    "P2O5_kg_ha",
    "K2O_kg_ha"
]

soil_summary = soil[soil_columns].agg(
    ["count", "mean", "median", "min", "max", "std"]
).T

soil_summary.to_csv(
    TABLE_FOLDER / "soil_test_summary.csv"
)

plt.figure()
plt.hist(soil["pH"], bins=10, edgecolor="black")
plt.xlabel("Soil pH")
plt.ylabel("Number of fields")
plt.title("Distribution of Soil pH (Synthetic Data)")
plt.tight_layout()
plt.savefig(FIGURE_FOLDER / "soil_ph_distribution.png")
plt.close()

# 3. Fertilizer and manure analysis
fertilizer_summary = fertilizer.groupby("input_type")[
    "application_rate_kg_per_ha"
].agg(
    ["count", "mean", "median", "min", "max"]
).reset_index()

fertilizer_summary.to_csv(
    TABLE_FOLDER / "fertilizer_application_summary.csv",
    index=False
)

plt.figure()
plt.bar(
    fertilizer_summary["input_type"],
    fertilizer_summary["mean"]
)
plt.xlabel("Input type")
plt.ylabel("Mean application rate (kg/ha)")
plt.title("Mean Fertilizer and Manure Application Rate")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURE_FOLDER / "fertilizer_application_rates.png")
plt.close()

# 4. Maize yield analysis
yield_summary = yield_data["yield_t_per_ha"].agg(
    ["count", "mean", "median", "min", "max", "std"]
)

yield_summary.to_csv(
    TABLE_FOLDER / "maize_yield_summary.csv"
)

plt.figure()
plt.hist(yield_data["yield_t_per_ha"], bins=10, edgecolor="black")
plt.xlabel("Maize yield (tonnes per hectare)")
plt.ylabel("Number of fields")
plt.title("Distribution of Maize Yield (Synthetic Data)")
plt.tight_layout()
plt.savefig(FIGURE_FOLDER / "maize_yield_distribution.png")
plt.close()

# 5. Farm information analysis
farm_summary = farm.groupby("slope_class")[
    "elevation_m"
].agg(
    ["count", "mean", "min", "max"]
).reset_index()

farm_summary.to_csv(
    TABLE_FOLDER / "farm_slope_summary.csv",
    index=False
)

# 6. Soil conservation practices
practice_columns = [
    "mulching",
    "reduced_tillage",
    "vegetative_barriers",
    "terrace_maintenance"
]

practice_summary = pd.DataFrame({
    "practice": practice_columns,
    "farmers_using": [
        conservation[column].sum()
        for column in practice_columns
    ],
    "total_records": [
        conservation[column].count()
        for column in practice_columns
    ]
})

practice_summary["percentage_using"] = (
    practice_summary["farmers_using"] /
    practice_summary["total_records"] * 100
)

practice_summary.to_csv(
    TABLE_FOLDER / "conservation_practice_summary.csv",
    index=False
)

plt.figure()
plt.bar(
    practice_summary["practice"],
    practice_summary["percentage_using"]
)
plt.xlabel("Conservation practice")
plt.ylabel("Use (%)")
plt.title("Adoption of Soil Conservation Practices")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURE_FOLDER / "conservation_practices.png")
plt.close()

# 7. Crop rotation and organic input analysis
rotation_summary = rotation.groupby(
    "crop_sequence"
).size().reset_index(name="number_of_fields")

rotation_summary.to_csv(
    TABLE_FOLDER / "crop_rotation_summary.csv",
    index=False
)

organic_summary = rotation[
    ["legume_in_rotation", "manure_or_compost_used"]
].apply(pd.Series.value_counts).fillna(0)

organic_summary.to_csv(
    TABLE_FOLDER / "organic_input_summary.csv"
)

# 8. Farmer soil knowledge analysis
knowledge_columns = [
    "soil_ever_tested",
    "received_training",
    "knows_purpose_of_pH_test",
    "can_name_NPK",
    "main_advice_source"
]

for column in knowledge_columns:
    result = knowledge[column].value_counts().reset_index()
    result.columns = [column, "number_of_farmers"]

    filename = column + "_summary.csv"
    result.to_csv(TABLE_FOLDER / filename, index=False)

# 9. Soil fertility management costs
cost_summary = costs.groupby("input_or_activity")[
    "amount_spent_npr"
].agg(
    ["count", "sum", "mean", "median", "min", "max"]
).reset_index()

cost_summary.to_csv(
    TABLE_FOLDER / "management_cost_summary.csv",
    index=False
)

plt.figure()
plt.bar(
    cost_summary["input_or_activity"],
    cost_summary["sum"]
)
plt.xlabel("Input or activity")
plt.ylabel("Total expenditure (NPR)")
plt.title("Soil Fertility Management Expenses")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURE_FOLDER / "management_costs.png")
plt.close()

# 10. Compare soil test results and maize yield
comparison = pd.merge(
    soil[["field_id", "pH", "organic_matter_pct"]],
    yield_data[["field_id", "yield_t_per_ha"]],
    on="field_id",
    how="inner"
)

comparison.to_csv(
    TABLE_FOLDER / "soil_and_yield_comparison.csv",
    index=False
)

if len(comparison) > 1:
    correlation = comparison[
        ["pH", "organic_matter_pct", "yield_t_per_ha"]
    ].corr()

    correlation.to_csv(
        TABLE_FOLDER / "soil_yield_correlation.csv"
    )

    plt.figure()
    plt.scatter(
        comparison["organic_matter_pct"],
        comparison["yield_t_per_ha"]
    )
    plt.xlabel("Organic matter (%)")
    plt.ylabel("Maize yield (tonnes/ha)")
    plt.title("Organic Matter and Maize Yield")
    plt.tight_layout()
    plt.savefig(FIGURE_FOLDER / "organic_matter_vs_yield.png")
    plt.close()

print("Analysis completed successfully!")
print("Summary tables saved in outputs/tables.")
print("Graphs saved in outputs/figures.")
print("IMPORTANT: All supplied datasets are synthetic.")
