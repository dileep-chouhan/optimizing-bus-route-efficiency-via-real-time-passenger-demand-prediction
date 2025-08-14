import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
# Set a random seed for reproducibility
np.random.seed(42)
# Generate synthetic data for bus route passenger demand
num_days = 365
num_routes = 5
data = {
    'Date': pd.to_datetime(pd.date_range(start='2023-01-01', periods=num_days)),
    'Route': np.random.choice(['A', 'B', 'C', 'D', 'E'], size=num_days),
    'Time': np.random.choice(['Morning', 'Afternoon', 'Evening'], size=num_days),
    'Passengers': np.random.randint(10, 150, size=num_days)  # Random passenger counts
}
df = pd.DataFrame(data)
# Introduce some seasonality (more passengers in summer)
df['Passengers'] = df['Passengers'] + (df['Date'].dt.month.isin([6, 7, 8])).astype(int) * 20
# --- 2. Data Cleaning and Feature Engineering ---
# No significant cleaning needed for synthetic data, but we can create useful features
# --- 3. Analysis ---
# Calculate average passenger demand per route and time of day
average_demand = df.groupby(['Route', 'Time'])['Passengers'].mean().unstack()
# --- 4. Visualization ---
plt.figure(figsize=(12, 6))
average_demand.plot(kind='bar', figsize=(10, 6))
plt.title('Average Passenger Demand per Route and Time of Day')
plt.xlabel('Route')
plt.ylabel('Average Passengers')
plt.xticks(rotation=0)
plt.legend(title='Time of Day')
plt.tight_layout()
# Save the plot to a file
output_filename = 'passenger_demand.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
#Further analysis could involve time series forecasting models (ARIMA, Prophet) to predict future demand.
#This would require additional libraries like statsmodels or fbprophet.  This example focuses on basic visualization.