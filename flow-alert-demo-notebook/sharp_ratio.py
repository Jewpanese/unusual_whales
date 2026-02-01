import pandas as pd
import numpy as np
from scipy.optimize import minimize

# Sheet ID provided by you
sheet_id = '1FeREskBgNt5lK0N7g6f-lTcneAD41YjcM0sq2JJ5Mr8'

# Read the CSV from Google Sheets link and ensure all columns are read as strings
url = f'https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv'
df_preview = pd.read_csv(url, dtype=str)

# Remove the first row with repeated 'Close' and ensure the numeric data is properly converted
df_cleaned = df_preview.iloc[1:].copy()  # Remove the header row with 'Close'
df_cleaned['Date'] = pd.to_datetime(df_cleaned['Date'])  # Convert Date column to datetime

# Convert the rest of the columns to numeric
for col in df_cleaned.columns[1:]:
    df_cleaned[col] = pd.to_numeric(df_cleaned[col], errors='coerce')

# Drop any rows with missing values (optional)
df_cleaned.dropna(inplace=True)

# Calculate daily returns for each asset
returns = df_cleaned.set_index('Date').pct_change().dropna()

# Define the risk-free rate for the Sharpe Ratio calculation
risk_free_rate = 0.01  # Example risk-free rate (can be adjusted)

# Define function to calculate Sharpe Ratio
def sharpe_ratio(weights, returns, risk_free_rate):
    portfolio_return = np.sum(returns.mean() * weights) * 252
    portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(returns.cov() * 252, weights)))
    sharpe = (portfolio_return - risk_free_rate) / portfolio_volatility
    return -sharpe  # Negative for minimization

# Define function to optimize portfolio weights
def optimize_portfolio(returns, risk_free_rate):
    num_assets = len(returns.columns)
    initial_guess = num_assets * [1. / num_assets,]
    bounds = tuple((0, 1) for _ in range(num_assets))
    constraints = ({'type': 'eq', 'fun': lambda weights: np.sum(weights) - 1})
    optimized_result = minimize(sharpe_ratio, initial_guess,
                                args=(returns, risk_free_rate),
                                method='SLSQP', bounds=bounds, constraints=constraints)
    return optimized_result.x  # Optimal weights

# Optimize portfolio for highest Sharpe Ratio
optimal_weights = optimize_portfolio(returns, risk_free_rate)

# Display the optimal portfolio weights
optimal_weights_df = pd.DataFrame({'Asset': returns.columns, 'Optimal Weight': optimal_weights})
print(optimal_weights_df)
