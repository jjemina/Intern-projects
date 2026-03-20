import pandas as pd
import numpy as np

# 1. Configuration
tickers = ['AAPL', 'AMZN', 'GOOGL', 'MSFT', 'TSLA']
days = 252 * 2  # 2 years of data
np.random.seed(42)

# 2. Generate Synthetic Historical Data for Line Chart
dates = pd.date_range(start='2024-01-01', periods=days)
data = {}
for ticker in tickers:
    # Random walk with a slight upward drift
    returns = np.random.normal(0.0005, 0.02, days)
    data[ticker] = 100 * (1 + returns).cumprod()

df_historical = pd.DataFrame(data)
df_historical['Date'] = dates
df_historical.to_csv('historical_prices.csv', index=False)

# 3. Generate Correlation Matrix
corr_matrix = df_historical[tickers].pct_change().corr()
corr_matrix.to_csv('correlation_matrix.csv')

# 4. Monte Carlo Simulation (for Histogram & KPIs)
simulations = 10000
final_values = np.random.normal(1.45, 0.5, simulations) # Centered around "Expected Return"
df_sim = pd.DataFrame({'Final_Portfolio_Value': final_values})
df_sim.to_csv('simulations.csv', index=False)

print("All CSV files for AlphaPulse have been generated.")