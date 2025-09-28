"""
Energy Trading Course - Exercise 2: Statistical Methods
======================================================

This exercise covers statistical methods for energy trading including:
- Time series analysis and stationarity testing
- Correlation and regression analysis
- Monte Carlo simulations
- Risk metrics and portfolio theory

Instructions:
1. Complete each exercise function
2. Run the tests to verify your solutions
3. Analyze the results and insights
4. Submit your completed exercise

Author: Energy Trading Course
Date: 2024
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Import statistical libraries
from scipy import stats
from scipy.optimize import minimize
from statsmodels.tsa.stattools import adfuller, kpss, coint
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import arch

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class StatisticalMethodsExercises:
    """
    Exercise class for statistical methods in energy trading
    """
    
    def __init__(self):
        """Initialize the exercise class"""
        self.results = {}
        
    def exercise_1_stationarity_testing(self):
        """
        Exercise 1: Stationarity Testing
        
        Task: Test different energy price series for stationarity
        and apply appropriate transformations.
        
        Returns:
            dict: Analysis results with insights
        """
        print("=" * 60)
        print("EXERCISE 1: STATIONARITY TESTING")
        print("=" * 60)
        
        # Generate synthetic energy price data
        np.random.seed(42)
        dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
        n = len(dates)
        
        # Create different types of time series
        # 1. Random walk (non-stationary)
        random_walk = np.cumsum(np.random.normal(0, 1, n)) + 50
        
        # 2. Trend-stationary series
        trend = np.linspace(50, 80, n)
        trend_stationary = trend + np.random.normal(0, 3, n)
        
        # 3. Stationary series (mean-reverting)
        stationary_series = 50 + np.random.normal(0, 5, n)
        
        # 4. Energy price with trend and seasonality
        trend_component = np.linspace(60, 90, n)
        seasonal_component = 10 * np.sin(2 * np.pi * np.arange(n) / 365.25)
        noise = np.random.normal(0, 2, n)
        energy_price = trend_component + seasonal_component + noise
        
        # Create DataFrame
        ts_data = pd.DataFrame({
            'Date': dates,
            'Random_Walk': random_walk,
            'Trend_Stationary': trend_stationary,
            'Stationary': stationary_series,
            'Energy_Price': energy_price
        })
        ts_data.set_index('Date', inplace=True)
        
        # TODO: Complete the stationarity testing
        # 1. Test each series for stationarity using ADF and KPSS tests
        # 2. Apply appropriate transformations (differencing, detrending)
        # 3. Retest transformed series
        # 4. Create visualizations
        
        # Your code here:
        def test_stationarity(timeseries, title):
            """Test stationarity using ADF and KPSS tests"""
            print(f"\\n{title} Stationarity Tests:")
            print("-" * 40)
            
            # ADF Test
            adf_result = adfuller(timeseries.dropna())
            print(f"ADF Test:")
            print(f"  ADF Statistic: {adf_result[0]:.6f}")
            print(f"  p-value: {adf_result[1]:.6f}")
            print(f"  Critical Values: {adf_result[4]}")
            
            if adf_result[1] <= 0.05:
                adf_stationary = True
                print("  Result: Stationary (reject null hypothesis)")
            else:
                adf_stationary = False
                print("  Result: Non-stationary (fail to reject null hypothesis)")
            
            # KPSS Test
            kpss_result = kpss(timeseries.dropna())
            print(f"\\nKPSS Test:")
            print(f"  KPSS Statistic: {kpss_result[0]:.6f}")
            print(f"  p-value: {kpss_result[1]:.6f}")
            print(f"  Critical Values: {kpss_result[3]}")
            
            if kpss_result[1] >= 0.05:
                kpss_stationary = True
                print("  Result: Stationary (fail to reject null hypothesis)")
            else:
                kpss_stationary = False
                print("  Result: Non-stationary (reject null hypothesis)")
            
            return adf_stationary, kpss_stationary
        
        # Test original series
        results = {}
        for col in ts_data.columns:
            adf_stat, kpss_stat = test_stationarity(ts_data[col], col)
            results[col] = {'adf_stationary': adf_stat, 'kpss_stationary': kpss_stat}
        
        # Apply transformations
        # 1. First difference for random walk
        ts_data['Random_Walk_Diff'] = ts_data['Random_Walk'].diff()
        
        # 2. Detrend for trend-stationary
        from scipy import signal
        ts_data['Trend_Stationary_Detrended'] = signal.detrend(ts_data['Trend_Stationary'])
        
        # 3. First difference for energy price
        ts_data['Energy_Price_Diff'] = ts_data['Energy_Price'].diff()
        
        # Test transformed series
        print("\\n" + "="*60)
        print("TESTING TRANSFORMED SERIES")
        print("="*60)
        
        transformed_results = {}
        for col in ['Random_Walk_Diff', 'Trend_Stationary_Detrended', 'Energy_Price_Diff']:
            if col in ts_data.columns:
                adf_stat, kpss_stat = test_stationarity(ts_data[col], col)
                transformed_results[col] = {'adf_stationary': adf_stat, 'kpss_stationary': kpss_stat}
        
        # Create visualizations
        fig, axes = plt.subplots(3, 2, figsize=(15, 18))
        
        # Original series
        for i, col in enumerate(['Random_Walk', 'Trend_Stationary', 'Stationary', 'Energy_Price']):
            if i < 4:
                row = i // 2
                col_idx = i % 2
                axes[row, col_idx].plot(ts_data.index, ts_data[col], linewidth=1, color='blue')
                axes[row, col_idx].set_title(f'{col} (Original)')\n                axes[row, col_idx].set_ylabel('Value')\n                axes[row, col_idx].grid(True, alpha=0.3)\n        \n        # Transformed series\n        for i, col in enumerate(['Random_Walk_Diff', 'Trend_Stationary_Detrended', 'Energy_Price_Diff']):\n            if i < 3:\n                row = i // 2\n                col_idx = i % 2\n                if row < 3 and col_idx < 2:\n                    axes[row, col_idx].plot(ts_data.index, ts_data[col], linewidth=1, color='red')\n                    axes[row, col_idx].set_title(f'{col} (Transformed)')\n                    axes[row, col_idx].set_ylabel('Value')\n                    axes[row, col_idx].grid(True, alpha=0.3)\n        \n        plt.tight_layout()\n        plt.show()\n        \n        # Store results\n        results_dict = {\n            'original_results': results,\n            'transformed_results': transformed_results,\n            'data': ts_data\n        }\n        \n        # Print insights\n        print(\"\\nSTATIONARITY TESTING INSIGHTS:\")\n        print(\"- ADF test: H0 = non-stationary, H1 = stationary\")\n        print(\"- KPSS test: H0 = stationary, H1 = non-stationary\")\n        print(\"- Differencing can make non-stationary series stationary\")\n        print(\"- Detrending can make trend-stationary series stationary\")\n        \n        self.results['exercise_1'] = results_dict\n        return results_dict\n    \n    def exercise_2_correlation_analysis(self):\n        \"\"\"\n        Exercise 2: Correlation Analysis\n        \n        Task: Analyze correlations between different energy commodities\n        and identify trading opportunities.\n        \n        Returns:\n            dict: Analysis results with insights\n        \"\"\"\n        print(\"\\n\" + \"=\" * 60)\n        print(\"EXERCISE 2: CORRELATION ANALYSIS\")\n        print(\"=\" * 60)\n        \n        # Generate correlated energy price data\n        np.random.seed(123)\n        dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')\n        n = len(dates)\n        \n        # Create base price series with different characteristics\n        # Oil price (trend + volatility)\n        oil_trend = np.linspace(60, 80, n)\n        oil_volatility = np.random.normal(0, 5, n)\n        oil_price = oil_trend + oil_volatility\n        \n        # Gas price (correlated with oil but with different volatility)\n        gas_price = 0.7 * oil_price + np.random.normal(0, 3, n) + 20\n        \n        # Electricity price (correlated with gas, higher volatility)\n        electricity_price = 0.8 * gas_price + np.random.normal(0, 8, n) + 30\n        \n        # Carbon price (less correlated, more volatile)\n        carbon_price = 0.3 * oil_price + np.random.normal(0, 10, n) + 25\n        \n        # Coal price (negatively correlated with gas)\n        coal_price = -0.4 * gas_price + np.random.normal(0, 4, n) + 40\n        \n        # Create DataFrame\n        energy_data = pd.DataFrame({\n            'Date': dates,\n            'Oil': oil_price,\n            'Gas': gas_price,\n            'Electricity': electricity_price,\n            'Carbon': carbon_price,\n            'Coal': coal_price\n        })\n        energy_data.set_index('Date', inplace=True)\n        \n        # TODO: Complete the correlation analysis\n        # 1. Calculate correlation matrix\n        # 2. Identify strong and weak correlations\n        # 3. Analyze rolling correlations\n        # 4. Create visualizations\n        \n        # Your code here:\n        # Step 1: Calculate correlation matrix\n        correlation_matrix = energy_data.corr()\n        \n        # Step 2: Identify strong correlations (|r| > 0.7)\n        strong_correlations = []\n        weak_correlations = []\n        \n        for i in range(len(correlation_matrix.columns)):\n            for j in range(i+1, len(correlation_matrix.columns)):\n                corr_value = correlation_matrix.iloc[i, j]\n                pair = (correlation_matrix.columns[i], correlation_matrix.columns[j])\n                \n                if abs(corr_value) > 0.7:\n                    strong_correlations.append((pair, corr_value))\n                elif abs(corr_value) < 0.3:\n                    weak_correlations.append((pair, corr_value))\n        \n        # Step 3: Calculate rolling correlations\n        window = 252  # 1 year\n        rolling_correlations = {}\n        \n        for i in range(len(energy_data.columns)):\n            for j in range(i+1, len(energy_data.columns)):\n                col1 = energy_data.columns[i]\n                col2 = energy_data.columns[j]\n                rolling_corr = energy_data[col1].rolling(window=window).corr(energy_data[col2])\n                rolling_correlations[f'{col1}_{col2}'] = rolling_corr\n        \n        # Step 4: Create visualizations\n        fig, axes = plt.subplots(2, 2, figsize=(15, 12))\n        \n        # Correlation heatmap\n        im = axes[0,0].imshow(correlation_matrix, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)\n        axes[0,0].set_xticks(range(len(correlation_matrix.columns)))\n        axes[0,0].set_yticks(range(len(correlation_matrix.columns)))\n        axes[0,0].set_xticklabels(correlation_matrix.columns)\n        axes[0,0].set_yticklabels(correlation_matrix.columns)\n        axes[0,0].set_title('Energy Commodities Correlation Matrix')\n        \n        # Add correlation values\n        for i in range(len(correlation_matrix.columns)):\n            for j in range(len(correlation_matrix.columns)):\n                text = axes[0,0].text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}', \n                                     ha='center', va='center', color='black')\n        \n        # Add colorbar\n        cbar = plt.colorbar(im, ax=axes[0,0])\n        cbar.set_label('Correlation Coefficient')\n        \n        # Price series comparison\n        axes[0,1].plot(energy_data.index, energy_data['Oil'], label='Oil', linewidth=2, color='black')\n        axes[0,1].plot(energy_data.index, energy_data['Gas'], label='Gas', linewidth=2, color='blue')\n        axes[0,1].plot(energy_data.index, energy_data['Electricity'], label='Electricity', linewidth=2, color='red')\n        axes[0,1].set_title('Energy Price Series Comparison')\n        axes[0,1].set_ylabel('Price')\n        axes[0,1].legend()\n        axes[0,1].grid(True, alpha=0.3)\n        \n        # Rolling correlations\n        for pair_name, rolling_corr in list(rolling_correlations.items())[:3]:  # Show first 3 pairs\n            axes[1,0].plot(energy_data.index, rolling_corr, label=pair_name, linewidth=2)\n        axes[1,0].set_title('Rolling Correlations (1-year window)')\n        axes[1,0].set_ylabel('Correlation')\n        axes[1,0].legend()\n        axes[1,0].grid(True, alpha=0.3)\n        \n        # Correlation distribution\n        corr_values = correlation_matrix.values[np.triu_indices_from(correlation_matrix.values, k=1)]\n        axes[1,1].hist(corr_values, bins=20, alpha=0.7, color='lightgreen', edgecolor='black')\n        axes[1,1].set_title('Distribution of Correlation Coefficients')\n        axes[1,1].set_xlabel('Correlation Coefficient')\n        axes[1,1].set_ylabel('Frequency')\n        axes[1,1].grid(True, alpha=0.3)\n        \n        plt.tight_layout()\n        plt.show()\n        \n        # Store results\n        results_dict = {\n            'correlation_matrix': correlation_matrix,\n            'strong_correlations': strong_correlations,\n            'weak_correlations': weak_correlations,\n            'rolling_correlations': rolling_correlations,\n            'data': energy_data\n        }\n        \n        # Print insights\n        print(\"\\nCORRELATION ANALYSIS RESULTS:\")\n        print(f\"Strong correlations (|r| > 0.7): {len(strong_correlations)}\")\n        print(f\"Weak correlations (|r| < 0.3): {len(weak_correlations)}\")\n        \n        print(\"\\nSTRONG CORRELATIONS:\")\n        for pair, corr in strong_correlations:\n            print(f\"- {pair[0]} vs {pair[1]}: {corr:.3f}\")\n        \n        print(\"\\nWEAK CORRELATIONS:\")\n        for pair, corr in weak_correlations:\n            print(f\"- {pair[0]} vs {pair[1]}: {corr:.3f}\")\n        \n        print(\"\\nCORRELATION ANALYSIS INSIGHTS:\")\n        print(\"- Strong correlations indicate potential hedging opportunities\")\n        print(\"- Weak correlations suggest diversification benefits\")\n        print(\"- Rolling correlations show how relationships change over time\")\n        print(\"- Correlation breakdowns can signal regime changes\")\n        \n        self.results['exercise_2'] = results_dict\n        return results_dict\n    \n    def exercise_3_monte_carlo_simulation(self):\n        \"\"\"\n        Exercise 3: Monte Carlo Simulation\n        \n        Task: Use Monte Carlo simulation to model energy price scenarios\n        and assess portfolio risk.\n        \n        Returns:\n            dict: Analysis results with insights\n        \"\"\"\n        print(\"\\n\" + \"=\" * 60)\n        print(\"EXERCISE 3: MONTE CARLO SIMULATION\")\n        print(\"=\" * 60)\n        \n        # Portfolio parameters\n        portfolio = {\n            'Oil': {'weight': 0.4, 'current_price': 75, 'volatility': 0.25},\n            'Gas': {'weight': 0.3, 'current_price': 45, 'volatility': 0.30},\n            'Electricity': {'weight': 0.2, 'current_price': 60, 'volatility': 0.35},\n            'Carbon': {'weight': 0.1, 'current_price': 30, 'volatility': 0.40}\n        }\n        \n        # Correlation matrix\n        correlation_matrix = np.array([\n            [1.00, 0.70, 0.60, 0.30],  # Oil\n            [0.70, 1.00, 0.80, 0.20],  # Gas\n            [0.60, 0.80, 1.00, 0.25],  # Electricity\n            [0.30, 0.20, 0.25, 1.00]   # Carbon\n        ])\n        \n        # Simulation parameters\n        n_simulations = 10000\n        time_horizon = 30  # days\n        \n        # TODO: Complete the Monte Carlo simulation\n        # 1. Generate correlated random returns\n        # 2. Simulate price paths\n        # 3. Calculate portfolio returns\n        # 4. Analyze risk metrics\n        \n        # Your code here:\n        # Step 1: Generate correlated random returns\n        np.random.seed(42)\n        \n        # Create Cholesky decomposition of correlation matrix\n        L = np.linalg.cholesky(correlation_matrix)\n        \n        # Generate independent random numbers\n        Z = np.random.normal(0, 1, (n_simulations, time_horizon, len(portfolio)))\n        \n        # Transform to correlated random numbers\n        correlated_returns = np.zeros((n_simulations, time_horizon, len(portfolio)))\n        for i in range(n_simulations):\n            for t in range(time_horizon):\n                correlated_returns[i, t, :] = L @ Z[i, t, :]\n        \n        # Step 2: Simulate price paths\n        commodities = list(portfolio.keys())\n        price_paths = np.zeros((n_simulations, time_horizon + 1, len(portfolio)))\n        \n        # Initialize with current prices\n        for j, commodity in enumerate(commodities):\n            price_paths[:, 0, j] = portfolio[commodity]['current_price']\n        \n        # Simulate price evolution\n        for i in range(n_simulations):\n            for t in range(time_horizon):\n                for j, commodity in enumerate(commodities):\n                    drift = 0.0001  # Small positive drift\n                    volatility = portfolio[commodity]['volatility']\n                    dt = 1/252  # Daily time step\n                    \n                    price_change = (drift - 0.5 * volatility**2) * dt + \\\n                                  volatility * np.sqrt(dt) * correlated_returns[i, t, j]\n                    \n                    price_paths[i, t+1, j] = price_paths[i, t, j] * np.exp(price_change)\n        \n        # Step 3: Calculate portfolio returns\n        portfolio_returns = np.zeros((n_simulations, time_horizon + 1))\n        portfolio_values = np.zeros((n_simulations, time_horizon + 1))\n        \n        # Initial portfolio value\n        initial_value = sum(portfolio[commodity]['weight'] * portfolio[commodity]['current_price'] \n                          for commodity in commodities)\n        portfolio_values[:, 0] = initial_value\n        \n        # Calculate portfolio evolution\n        for i in range(n_simulations):\n            for t in range(time_horizon + 1):\n                portfolio_value = sum(portfolio[commodity]['weight'] * price_paths[i, t, j] \n                                    for j, commodity in enumerate(commodities))\n                portfolio_values[i, t] = portfolio_value\n                \n                if t > 0:\n                    portfolio_returns[i, t] = (portfolio_value - portfolio_values[i, t-1]) / portfolio_values[i, t-1]\n        \n        # Step 4: Analyze risk metrics\n        final_returns = (portfolio_values[:, -1] - initial_value) / initial_value\n        \n        # Calculate VaR and CVaR\n        var_95 = np.percentile(final_returns, 5)\n        var_99 = np.percentile(final_returns, 1)\n        cvar_95 = np.mean(final_returns[final_returns <= var_95])\n        cvar_99 = np.mean(final_returns[final_returns <= var_99])\n        \n        # Calculate other risk metrics\n        mean_return = np.mean(final_returns)\n        volatility = np.std(final_returns)\n        sharpe_ratio = mean_return / volatility if volatility > 0 else 0\n        \n        # Maximum drawdown\n        max_drawdowns = []\n        for i in range(n_simulations):\n            peak = portfolio_values[i, 0]\n            max_dd = 0\n            for t in range(1, time_horizon + 1):\n                if portfolio_values[i, t] > peak:\n                    peak = portfolio_values[i, t]\n                drawdown = (peak - portfolio_values[i, t]) / peak\n                max_dd = max(max_dd, drawdown)\n            max_drawdowns.append(max_dd)\n        \n        avg_max_drawdown = np.mean(max_drawdowns)\n        \n        # Create visualizations\n        fig, axes = plt.subplots(2, 2, figsize=(15, 12))\n        \n        # Price paths (sample)\n        sample_paths = np.random.choice(n_simulations, 100, replace=False)\n        for i in sample_paths:\n            axes[0,0].plot(range(time_horizon + 1), portfolio_values[i, :], alpha=0.1, color='blue')\n        axes[0,0].set_title('Sample Portfolio Value Paths')\n        axes[0,0].set_xlabel('Days')\n        axes[0,0].set_ylabel('Portfolio Value')\n        axes[0,0].grid(True, alpha=0.3)\n        \n        # Final returns distribution\n        axes[0,1].hist(final_returns, bins=50, alpha=0.7, color='green', edgecolor='black')\n        axes[0,1].axvline(var_95, color='red', linestyle='--', label=f'VaR 95%: {var_95:.2%}')\n        axes[0,1].axvline(var_99, color='darkred', linestyle='--', label=f'VaR 99%: {var_99:.2%}')\n        axes[0,1].set_title('Final Returns Distribution')\n        axes[0,1].set_xlabel('Returns')\n        axes[0,1].set_ylabel('Frequency')\n        axes[0,1].legend()\n        axes[0,1].grid(True, alpha=0.3)\n        \n        # Risk metrics comparison\n        risk_metrics = ['Mean Return', 'Volatility', 'Sharpe Ratio', 'Max Drawdown']\n        risk_values = [mean_return, volatility, sharpe_ratio, avg_max_drawdown]\n        \n        bars = axes[1,0].bar(risk_metrics, risk_values, color=['blue', 'red', 'green', 'orange'], alpha=0.7)\n        axes[1,0].set_title('Portfolio Risk Metrics')\n        axes[1,0].set_ylabel('Value')\n        axes[1,0].tick_params(axis='x', rotation=45)\n        \n        # Add value labels on bars\n        for bar, value in zip(bars, risk_values):\n            height = bar.get_height()\n            axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 0.001,\n                          f'{value:.3f}', ha='center', va='bottom')\n        \n        # VaR and CVaR comparison\n        var_levels = ['VaR 95%', 'VaR 99%', 'CVaR 95%', 'CVaR 99%']\n        var_values = [var_95, var_99, cvar_95, cvar_99]\n        \n        bars = axes[1,1].bar(var_levels, var_values, color=['red', 'darkred', 'orange', 'darkorange'], alpha=0.7)\n        axes[1,1].set_title('Value at Risk and Conditional VaR')\n        axes[1,1].set_ylabel('Returns')\n        axes[1,1].tick_params(axis='x', rotation=45)\n        \n        # Add value labels on bars\n        for bar, value in zip(bars, var_values):\n            height = bar.get_height()\n            axes[1,1].text(bar.get_x() + bar.get_width()/2., height + 0.001,\n                          f'{value:.2%}', ha='center', va='bottom')\n        \n        plt.tight_layout()\n        plt.show()\n        \n        # Store results\n        results_dict = {\n            'portfolio': portfolio,\n            'price_paths': price_paths,\n            'portfolio_values': portfolio_values,\n            'final_returns': final_returns,\n            'risk_metrics': {\n                'mean_return': mean_return,\n                'volatility': volatility,\n                'sharpe_ratio': sharpe_ratio,\n                'var_95': var_95,\n                'var_99': var_99,\n                'cvar_95': cvar_95,\n                'cvar_99': cvar_99,\n                'avg_max_drawdown': avg_max_drawdown\n            }\n        }\n        \n        # Print insights\n        print(\"\\nMONTE CARLO SIMULATION RESULTS:\")\n        print(f\"Number of simulations: {n_simulations:,}\")\n        print(f\"Time horizon: {time_horizon} days\")\n        print(f\"Initial portfolio value: ${initial_value:.2f}\")\n        \n        print(\"\\nRISK METRICS:\")\n        print(f\"Mean return: {mean_return:.2%}\")\n        print(f\"Volatility: {volatility:.2%}\")\n        print(f\"Sharpe ratio: {sharpe_ratio:.3f}\")\n        print(f\"Average max drawdown: {avg_max_drawdown:.2%}\")\n        \n        print(\"\\nVALUE AT RISK:\")\n        print(f\"VaR 95%: {var_95:.2%}\")\n        print(f\"VaR 99%: {var_99:.2%}\")\n        print(f\"CVaR 95%: {cvar_95:.2%}\")\n        print(f\"CVaR 99%: {cvar_99:.2%}\")\n        \n        print(\"\\nMONTE CARLO SIMULATION INSIGHTS:\")\n        print(\"- Monte Carlo simulation provides comprehensive risk assessment\")\n        print(\"- VaR and CVaR quantify potential losses at different confidence levels\")\n        print(\"- Correlation structure affects portfolio risk significantly\")\n        print(\"- Scenario analysis helps in stress testing and risk management\")\n        \n        self.results['exercise_3'] = results_dict\n        return results_dict\n    \n    def run_all_exercises(self):\n        \"\"\"Run all exercises and generate summary report\"\"\"\n        print(\"ENERGY TRADING COURSE - EXERCISE 2: STATISTICAL METHODS\")\n        print(\"=\" * 80)\n        \n        # Run all exercises\n        self.exercise_1_stationarity_testing()\n        self.exercise_2_correlation_analysis()\n        self.exercise_3_monte_carlo_simulation()\n        \n        # Generate summary report\n        self.generate_summary_report()\n    \n    def generate_summary_report(self):\n        \"\"\"Generate a summary report of all exercises\"\"\"\n        print(\"\\n\" + \"=\" * 80)\n        print(\"SUMMARY REPORT\")\n        print(\"=\" * 80)\n        \n        print(\"\\nEXERCISE COMPLETION STATUS:\")\n        for exercise_name in self.results.keys():\n            print(f\"✓ {exercise_name.replace('_', ' ').title()}: Completed\")\n        \n        print(\"\\nKEY LEARNINGS:\")\n        print(\"1. Stationarity testing is fundamental for time series analysis\")\n        print(\"2. Correlation analysis reveals relationships between energy commodities\")\n        print(\"3. Monte Carlo simulation provides comprehensive risk assessment\")\n        print(\"4. Statistical methods are essential tools for energy trading\")\n        \n        print(\"\\nNEXT STEPS:\")\n        print(\"- Review the statistical analysis results and insights\")\n        print(\"- Practice with real energy market data\")\n        print(\"- Explore advanced statistical techniques\")\n        print(\"- Move to the next lesson: Algorithmic Trading Strategies\")\n        \n        print(\"\\n\" + \"=\" * 80)\n        print(\"EXERCISE 2 COMPLETED SUCCESSFULLY!\")\n        print(\"=\" * 80)\n\ndef main():\n    \"\"\"Main function to run the exercises\"\"\"\n    exercises = StatisticalMethodsExercises()\n    exercises.run_all_exercises()\n\nif __name__ == \"__main__\":\n    main()
