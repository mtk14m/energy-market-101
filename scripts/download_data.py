"""
Data Download Utility for Energy Trading Course
==============================================

This script downloads real energy market data for the course exercises.
"""

import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
import os

def download_energy_data():
    """Download energy market data from various sources"""
    
    # Define energy tickers
    tickers = {
        'Brent_Oil': 'BZ=F',  # Brent Crude Oil Futures
        'WTI_Oil': 'CL=F',    # WTI Crude Oil Futures
        'Natural_Gas': 'NG=F', # Natural Gas Futures
        'Heating_Oil': 'HO=F', # Heating Oil Futures
        'Gasoline': 'RB=F'     # Gasoline Futures
    }
    
    # Download data
    data = {}
    for name, ticker in tickers.items():
        try:
            print(f"Downloading {name} ({ticker})...")
            df = yf.download(ticker, start='2020-01-01', end='2024-01-01')
            data[name] = df
            print(f"✓ Downloaded {len(df)} records for {name}")
        except Exception as e:
            print(f"✗ Error downloading {name}: {e}")
    
    # Save to CSV files
    os.makedirs('data', exist_ok=True)
    for name, df in data.items():
        filename = f"data/{name.lower()}_data.csv"
        df.to_csv(filename)
        print(f"✓ Saved {filename}")
    
    return data

if __name__ == "__main__":
    download_energy_data()
