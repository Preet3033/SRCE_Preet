import pandas as pd

# Define weights and scores for each indicator
indicators = [
    {"Dimension": "E", "Indicator": "CO2 intensity", "Weight": 30, "Score": 40},
    {"Dimension": "E", "Indicator": "Renewables", "Weight": 10, "Score": 10},
    {"Dimension": "E", "Indicator": "Water intensity", "Weight": 5, "Score": 60},
    {"Dimension": "E", "Indicator": "Waste/recycling", "Weight": 5, "Score": 60},
    {"Dimension": "S", "Indicator": "Safety (LTIFR)", "Weight": 10, "Score": 100},
    {"Dimension": "S", "Indicator": "Training", "Weight": 5, "Score": 60},
    {"Dimension": "S", "Indicator": "CSR spend", "Weight": 8, "Score": 80},
    {"Dimension": "S", "Indicator": "Gender diversity", "Weight": 7, "Score": 20},
    {"Dimension": "G", "Indicator": "Board independence", "Weight": 8, "Score": 60},
    {"Dimension": "G", "Indicator": "Anti-corruption", "Weight": 5, "Score": 70},
    {"Dimension": "G", "Indicator": "ESG disclosure", "Weight": 7, "Score": 80},
]

# Calculate contributions
for ind in indicators:
    ind["Contribution"] = ind["Weight"] * ind["Score"] / 100

# Create DataFrame
df = pd.DataFrame(indicators)

# Calculate total ESG score
total_score = df["Contribution"].sum()

# Display results
print("SAIL ESG Rating Table")
print(df)
print("\nFinal ESG Score:", round(total_score, 1), "/ 100")
