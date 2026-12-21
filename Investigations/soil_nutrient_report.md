# SOIL FERTILITY AND MAIZE PRODUCTIVITY IN NEPAL'S HILL TERRACES
## An Integrated Analysis of Soil Conditions, Fertilizer Use, Farm Management and Maize Yield

**Project focus:** Soil fertility management in hill terrace farming  
**Main crop:** Maize  
**Study context:** Hill villages in Nepal  
**Dataset basis:** Eight CSV datasets supplied for the group project  
**Analysis date:** 21/12/2026  


---

## 1. Executive Summary

This project examines soil fertility management and maize productivity in hill terrace farming. It brings together eight datasets to understand maize yield, fertilizer and manure application, soil nutrient status, soil-conservation practices, crop rotation, farm-management costs and farmers' knowledge of soil management.

The analysis covers 100 synthetic farm records for several farm-management investigations and 60 synthetic soil-test records. The datasets are connected through farmer and field identification codes where applicable.

The maize-yield dataset reports an average yield of 2.75 tonnes per hectare and a median of 2.76 tonnes per hectare. The soil-test dataset reports an average pH of 5.57 and average organic matter of 2.33%. The fertilizer dataset shows differences in application rates across chemical and organic inputs. The soil-conservation dataset records terrace maintenance as the most frequently used practice, while the crop-rotation dataset records differences in legume and organic-input use.

All supplied farm-level records are marked SYNTHETIC. Therefore, the findings demonstrate statistical analysis methods and relationships within sample data. They must not be presented as verified measurements of actual farmers or fields.

## 2. Problem Statement

Maize is an important crop for households in Nepal's hill regions. However, terrace farming can face challenges such as soil erosion, nutrient depletion, declining organic matter, imbalanced fertilizer application and differences in soil-management practices.

Understanding these issues requires information about crop yield, soil properties, fertilizer use, organic inputs, conservation practices and farmers' knowledge.

Without combining these different types of information, it is difficult to describe the overall soil-fertility management system.

This project brings together multiple datasets to examine these areas and demonstrate how data analysis can support better soil-fertility management decisions.

## 3. Goal and Objectives

### Goal

To analyse soil fertility management and maize productivity in hill terrace farming using multiple datasets and statistical methods.

### Objectives

- Examine maize yield and its variation among farm records.
- Analyse chemical fertilizer and organic manure application rates.
- Examine soil pH, organic matter and nutrient levels.
- Identify commonly recorded soil-conservation practices.
- Analyse crop rotation and organic-input use.
- Examine expenditure on soil-fertility management.
- Describe farmers' knowledge of soil testing and nutrient management.
- Compare maize yield across different management groups.
- Identify data limitations and areas requiring further research.

## 4. Research Methodology

This project uses eight CSV datasets supplied for the group project. Python was used to read, organize, analyse and visualize the data.

### 4.1 Data Collection and Preparation

The following steps were followed:

1. Collected the eight CSV files supplied for the project.
2. Stored the original datasets in the `data/` folder.
3. Inspected column names, field IDs and farmer IDs.
4. Checked the data-status column.
5. Identified the variables required for each analysis.
6. Used Python and Pandas for data processing and statistical calculations.
7. Generated summary tables and graphs.
8. Stored the results in the `outputs/` folder.
9. Interpreted the results while considering the limitations of synthetic data.

### 4.2 Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and calculations |
| Pandas | Reading and processing CSV files |
| Matplotlib | Creating graphs and visualizations |
| VS Code | Writing and running Python scripts |
| GitHub | Project version control and collaboration |
| CSV files | Storing structured datasets |

### 4.3 Statistical Methods

The project uses:

- Mean and median
- Minimum and maximum
- Range
- Variance and standard deviation
- Frequency distributions
- Percentages and ratios
- Grouped summaries
- Histograms and bar charts
- Box plots and comparisons

## 5. Dataset Inventory and Data Provenance

The project uses eight datasets covering different aspects of soil fertility and maize production.

| Dataset | Records / coverage | Main purpose |
|---|---|---|
| `maize_farm_information.csv` | 100 farm records | Farm area, elevation, slope and season |
| `maize_yield_records.csv` | 100 field records | Maize production and yield |
| `fertilizer_manure_application.csv` | Multiple input records across 100 fields | Chemical fertilizer and organic manure rates |
| `soil_test_results.csv` | 60 soil samples | Soil pH, organic matter, N, P and K |
| `soil_conservation_practices.csv` | 100 farmer records | Conservation practices |
| `crop_rotation_organic_inputs.csv` | 100 field records | Crop sequence, legumes and organic inputs |
| `soil_fertility_management_costs.csv` | Multiple expense records | Fertility-management expenditure |
| `farmer_soil_knowledge.csv` | 100 farmer records | Soil-testing knowledge, training and advice sources |

**Data provenance:** The supplied farm-level records are marked SYNTHETIC. They are demonstration datasets and are not verified field observations.

## 6. Findings and Analysis

### 6.1 Maize Productivity

The maize-yield dataset contains 100 synthetic farm records from the 2026 summer maize season.

Yield per hectare was calculated using:

**Yield (tonnes/ha) = Harvested maize (kg) ÷ (Cultivated area (ha) × 1,000)**

| Statistical measure | Result |
|---|---:|
| Number of farms | 100 |
| Mean yield | 2.75 t/ha |
| Median yield | 2.76 t/ha |
| Minimum yield | 0.87 t/ha |
| Maximum yield | 4.31 t/ha |
| Range | 3.44 t/ha |
| Standard deviation | 0.65 t/ha |

The 2–3 tonnes per hectare interval contains the largest number of farm records, with 51 farms.

**Observation:** The synthetic dataset demonstrates variation in maize yield across the 100 farm records. It does not establish actual maize productivity in the study area.

### 6.2 Fertilizer and Manure Application

This dataset records five types of agricultural inputs:

- Urea
- DAP
- Potash
- Farmyard manure
- Compost

Application rates were calculated per hectare using the quantity applied and cultivated area.

| Input | Mean application rate (kg/ha) | Median (kg/ha) |
|---|---:|---:|
| Urea | 105.19 | 94.72 |
| DAP | 54.65 | 48.88 |
| Potash | 21.57 | 18.25 |
| Farmyard manure | 7,193.44 | 6,707.42 |
| Compost | 3,610.29 | 3,058.74 |

**Observation:** The mean and median application rates differ among the five input types. Farmyard manure has the highest application rate by weight. These figures describe the synthetic dataset and are not fertilizer recommendations.

### 6.3 Soil Nutrient and Organic Matter Status

The soil-test dataset contains 60 synthetic soil-test records. It includes pH, organic matter, total nitrogen, phosphorus and potassium measurements.

| Soil parameter | Mean | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|
| pH | 5.57 | 5.51 | 4.70 | 6.60 |
| Organic matter (%) | 2.33 | 2.39 | 0.84 | 4.54 |
| Total nitrogen (%) | 0.118 | 0.117 | 0.048 | 0.215 |
| P₂O₅ (kg/ha) | 46.31 | 42.20 | 11.80 | 134.80 |
| K₂O (kg/ha) | 168.74 | 158.10 | 78.80 | 361.00 |

**Observation:** The soil-test values vary across the 60 records. The average pH is 5.57, while organic matter averages 2.33%. These values should be interpreted as synthetic sample results, not verified soil conditions in actual hill farms.

### 6.4 Soil-Conservation Practices

The dataset records four practices:

- Mulching
- Reduced tillage
- Vegetative barriers
- Terrace maintenance

| Conservation practice | Farmers using it | Percentage |
|---|---:|---:|
| Terrace maintenance | 58 | 58% |
| Vegetative barriers | 35 | 35% |
| Mulching | 33 | 33% |
| Reduced tillage | 23 | 23% |

A total of 88 out of 100 synthetic farmer records include at least one of the four practices.

**Observation:** Terrace maintenance is the most frequently recorded practice, while reduced tillage is the least frequently recorded practice. These figures describe the demonstration dataset only.

### 6.5 Crop Rotation and Organic Inputs

The crop-rotation dataset examines crop sequences, legume inclusion and manure or compost use.

| Indicator | Result |
|---|---:|
| Total farm records | 100 |
| Records including legumes in rotation | 33 (33%) |
| Records reporting manure or compost use | 67 (67%) |
| Most common crop sequence | Maize-fallow (26%) |

**Observation:** The dataset demonstrates differences in crop sequences and organic-input practices. The presence of legumes and organic inputs does not by itself establish an improvement in soil fertility or maize yield.

### 6.6 Soil-Fertility Management Costs

The cost dataset records expenditure under different categories:

- Chemical fertilizer
- Manure and compost
- Labour
- Transport
- Soil testing

It also includes farmer and field identifiers, expenditure amounts and the relevant period.

The analysis groups expenditure by input or activity to examine how soil-fertility management costs can be compared.

**Observation:** The dataset provides a structure for analysing farm expenditure. Since the records are synthetic, the values cannot establish the actual cost of soil-fertility management for hill farmers.

### 6.7 Farmers Soil Knowledge and Awareness

The farmer-knowledge dataset examines:

- Whether farmers have tested their soil.
- Whether they have received agricultural training.
- Whether they understand the purpose of pH testing.
- Whether they can identify NPK nutrients.
- Their main sources of agricultural advice.

Frequency tables and percentage summaries are suitable for examining these responses.

**Observation:** These variables help demonstrate how farmer knowledge and access to technical advice can be studied. The synthetic responses cannot be used to make claims about the actual knowledge of farmers in the study area.

### 6.8 Maize Yield by Management Group

The final analysis combines maize-yield information with management variables such as manure use and crop rotation.

The purpose is to compare yield distributions between groups using:

- Mean yield
- Median yield
- Minimum and maximum yield
- Range
- Standard deviation
- Number of farms in each group

Box plots can be used to visualize differences between management groups.

**Interpretation caution:** Differences between groups do not prove that a particular management practice caused higher or lower maize yield. Soil properties, rainfall, variety, farm size, slope and planting dates may also influence yield.

## 7. Overall Interpretation and Discussion

The eight datasets provide a combined view of several important areas of soil fertility management.

The maize-yield dataset demonstrates variation in productivity across farm records. The fertilizer dataset shows differences in the application rates of chemical and organic inputs. The soil-test dataset describes variation in soil properties, while the conservation and crop-rotation datasets demonstrate how different management practices can be summarized.

The cost and farmer-knowledge datasets add two further dimensions: the financial requirements of soil-fertility management and the availability of soil-management knowledge.

Together, these datasets demonstrate why soil fertility should not be studied using only one variable. Maize productivity, soil conditions, fertilizer use, organic inputs, conservation practices and farmer knowledge are related areas that require combined analysis.

However, the synthetic nature of the data prevents the project from establishing actual relationships or causal effects among these factors.

## 8. Data Limitations and Knowledge Gaps

The project has the following limitations:

1. All supplied farm-level datasets are marked SYNTHETIC.
2. The records are not verified through actual farmer interviews or field measurements.
3. The soil-test results are demonstration records rather than verified laboratory results from actual farms.
4. The datasets do not establish actual maize productivity in the study area.
5. Differences in fertilizer application do not establish whether the rates are suitable for particular crops or soils.
6. The cost records cannot establish actual farm expenditure.
7. The farmer-knowledge records cannot establish actual awareness or training levels.
8. Group comparisons cannot establish that a management practice caused a change in yield.
9. Additional real-world information about rainfall, irrigation, crop variety, planting dates and soil conditions would be needed for stronger conclusions.

## 9. Recommendations

1. Collect actual maize yield and cultivated-area information from farmers.
2. Obtain verified soil-test results from recognized laboratories.
3. Record fertilizer and manure quantities separately for each field.
4. Encourage soil testing before making fertilizer decisions.
5. Promote balanced nutrient management using suitable chemical and organic inputs.
6. Encourage appropriate conservation practices such as terrace maintenance, mulching and vegetative barriers.
7. Record crop rotation and legume integration practices over multiple seasons.
8. Maintain accurate records of labour, fertilizer, manure, transport and soil-testing costs.
9. Improve farmer access to agricultural training and reliable technical advice.
10. Conduct further research using real, linked farm-level data before making recommendations for particular locations.

## 10. Conclusion

This project combines eight datasets to demonstrate an integrated analysis of soil fertility management and maize productivity in Nepal's hill terrace farming context.

The analysis covers maize yield, fertilizer and manure application, soil nutrient status, soil-conservation practices, crop rotation, organic inputs, management costs and farmer knowledge.

The supplied synthetic datasets demonstrate how statistical methods and visualizations can be used to organize and interpret information across different aspects of agriculture.

However, the results cannot be treated as verified evidence of actual farming conditions. Real field observations, laboratory results and farmer interviews would be required to establish the current situation and identify appropriate interventions.

Overall, the project provides an organized analytical framework for understanding soil fertility management and planning further research to support sustainable maize production in hill terrace farming.

## 11. References and Data Sources

- Supplied project datasets: eight CSV files stored in the `data/` folder.
- National Soil Science Research Centre / Nepal Agricultural Research Council – soil research and soil information.
- Ministry of Agriculture and Livestock Development, Nepal – agricultural statistics and publications.
- National Statistics Office, Nepal – National Sample Census of Agriculture 2021/22.
- Python documentation: https://docs.python.org/3/
- Pandas documentation: https://pandas.pydata.org/docs/
- Matplotlib documentation: https://matplotlib.org/stable/

## 12. Appendix – Project Files and Outputs

### Original datasets

- `data/maize_farm_information.csv`
- `data/maize_yield_records.csv`
- `data/fertilizer_manure_application.csv`
- `data/soil_test_results.csv`
- `data/soil_conservation_practices.csv`
- `data/crop_rotation_organic_inputs.csv`
- `data/soil_fertility_management_costs.csv`
- `data/farmer_soil_knowledge.csv`

### Analysis script

- `analysis/analyze_all_datasets.py`

### Output tables

- `outputs/tables/dataset_status_summary.csv`
- `outputs/tables/soil_test_summary.csv`
- `outputs/tables/fertilizer_application_summary.csv`
- `outputs/tables/maize_yield_summary.csv`
- `outputs/tables/farm_slope_summary.csv`
- `outputs/tables/conservation_practice_summary.csv`
- `outputs/tables/crop_rotation_summary.csv`
- `outputs/tables/organic_input_summary.csv`
- `outputs/tables/management_cost_summary.csv`
- `outputs/tables/soil_and_yield_comparison.csv`
- `outputs/tables/soil_yield_correlation.csv`
- `outputs/tables/soil_ever_tested_summary.csv`
- `outputs/tables/received_training_summary.csv`
- `outputs/tables/main_advice_source_summary.csv`
- `outputs/tables/knows_purpose_of_pH_test_summary.csv`
- `outputs/tables/can_name_NPK_summary.csv`

### Output figures

- `outputs/figures/soil_ph_distribution.png`
- `outputs/figures/fertilizer_application_rates.png`
- `outputs/figures/maize_yield_distribution.png`
- `outputs/figures/conservation_practices.png`
- `outputs/figures/management_costs.png`
- `outputs/figures/organic_matter_vs_yield.png`

