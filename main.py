import numpy as np
import pandas as pd

# Simulate public health intervention data (e.g., countries or regions)
interventions = ['HPV Vaccination', 'Hypertension Screening', 'TB Contact Tracing', 'Malaria ITN']
data = []

for i in interventions:
    cost_per_person = np.random.uniform(10, 200)
    coverage = np.random.uniform(0.2, 0.9)
    effectiveness = coverage * np.random.beta(5, 2)  # diminishing returns
    cases_averted_per_1000 = effectiveness * 50
    deaths_averted_per_1000 = cases_averted_per_1000 * np.random.uniform(0.05, 0.2)
    dalys_averted_per_1000 = deaths_averted_per_1000 * 10 + (cases_averted_per_1000 - deaths_averted_per_1000 * 0.1) * 2.5

    data.append([
        i, cost_per_person, coverage, effectiveness,
        cases_averted_per_1000, deaths_averted_per_1000, dalys_averted_per_1000
    ])

df = pd.DataFrame(data, columns=[
    'intervention', 'cost_per_person', 'coverage', 'effectiveness',
    'cases_averted_per_1000', 'deaths_averted_per_1000', 'dalys_averted_per_1000'
])

# Cost per DALY averted (core CEA metric)
df['cost_per_daly_averted'] = df['cost_per_person'] / (df['dalys_averted_per_1000'] / 1000)

# Sort by cost-effectiveness (lower = better)
df = df.sort_values('cost_per_daly_averted')

# WHO threshold check (<3xGDP per capita = cost-effective)
gdp_per_capita = 2500  # USD, example for LMIC
df['recommended'] = df['cost_per_daly_averted'] < (3 * gdp_per_capita)

print("Cost-Effectiveness Ranking (Lowest Cost per DALY → Highest):")
print(df[['intervention', 'cost_per_daly_averted', 'recommended']].round(2))
