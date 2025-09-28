"""
Energy Trading Mastery Course - Setup Script
============================================

This script sets up the environment for the Energy Trading Mastery Course.
It installs all required dependencies and creates the necessary directory structure.

Usage:
    python setup.py

Author: Energy Trading Course
Date: 2024
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def create_directory_structure():
    """Create the course directory structure"""
    print("Creating directory structure...")
    
    directories = [
        "01_energy_markets_fundamentals",
        "02_statistical_methods", 
        "03_algorithmic_trading",
        "04_machine_learning",
        "05_practical_implementation",
        "06_case_studies",
        "exercises",
        "data",
        "notebooks",
        "scripts",
        "docs",
        "tests"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    # Create subdirectories for each phase
    phase_directories = {
        "01_energy_markets_fundamentals": [
            "01_introduction_to_energy_markets",
            "02_oil_markets_deep_dive", 
            "03_natural_gas_lng_markets",
            "04_electricity_markets",
            "05_carbon_markets",
            "06_trading_infrastructure"
        ],
        "02_statistical_methods": [
            "01_time_series_analysis",
            "02_correlation_regression",
            "03_advanced_statistical_techniques",
            "04_risk_metrics_portfolio_theory"
        ],
        "03_algorithmic_trading": [
            "01_market_making_liquidity",
            "02_momentum_mean_reversion",
            "03_arbitrage_spread_trading",
            "04_options_derivatives_strategies"
        ],
        "04_machine_learning": [
            "01_introduction_to_ml_energy_trading",
            "02_predictive_modeling",
            "03_advanced_ml_techniques",
            "04_reinforcement_learning_trading"
        ],
        "05_practical_implementation": [
            "01_real_world_trading_scenarios",
            "02_portfolio_management_optimization",
            "03_regulatory_compliance_ethics",
            "04_career_development_final_project"
        ]
    }
    
    for phase, subdirs in phase_directories.items():
        for subdir in subdirs:
            full_path = Path(phase) / subdir
            full_path.mkdir(parents=True, exist_ok=True)
            print(f"✓ Created subdirectory: {full_path}")

def install_dependencies():
    """Install required Python packages"""
    print("\nInstalling Python dependencies...")
    
    try:
        # Install from requirements.txt
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Successfully installed all dependencies")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        print("Please install manually using: pip install -r requirements.txt")
        return False
    
    return True

def create_sample_data():
    """Create sample data files for the course"""
    print("\nCreating sample data files...")
    
    # Create sample energy price data
    import pandas as pd
    import numpy as np
    from datetime import datetime, timedelta
    
    # Generate sample data
    dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
    n = len(dates)
    
    # Oil prices (Brent)
    oil_prices = 60 + np.cumsum(np.random.normal(0.05, 2, n))
    
    # Gas prices (TTF)
    gas_prices = 30 + np.cumsum(np.random.normal(0.03, 1.5, n))
    
    # Electricity prices (EPEX)
    electricity_prices = 50 + np.cumsum(np.random.normal(0.02, 3, n))
    
    # Carbon prices (EU ETS)
    carbon_prices = 25 + np.cumsum(np.random.normal(0.01, 1, n))
    
    # Create DataFrame
    sample_data = pd.DataFrame({
        'Date': dates,
        'Brent_Oil': oil_prices,
        'TTF_Gas': gas_prices,
        'EPEX_Electricity': electricity_prices,
        'EU_ETS_Carbon': carbon_prices
    })
    
    # Save to data directory
    data_path = Path("data") / "sample_energy_prices.csv"
    sample_data.to_csv(data_path, index=False)
    print(f"✓ Created sample data: {data_path}")
    
    # Create sample market data
    market_data = pd.DataFrame({
        'Commodity': ['Oil', 'Gas', 'Electricity', 'Carbon'],
        'Exchange': ['ICE', 'ICE', 'EPEX', 'ICE'],
        'Contract_Size': [1000, 1000, 1, 1000],
        'Unit': ['barrels', 'MWh', 'MWh', 'tonnes CO2'],
        'Trading_Hours': ['24/7', '24/7', '24/7', '24/7']
    })
    
    market_path = Path("data") / "sample_market_info.csv"
    market_data.to_csv(market_path, index=False)
    print(f"✓ Created market info: {market_path}")

def create_config_files():
    """Create configuration files for the course"""
    print("\nCreating configuration files...")
    
    # Create .env template
    env_template = """# Energy Trading Course Configuration
# Copy this file to .env and fill in your values

# Data sources (optional - course works with sample data)
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key_here
QUANDL_API_KEY=your_quandl_key_here

# Database settings (optional)
DATABASE_URL=postgresql://username:password@localhost:5432/energy_trading

# Trading platform settings (for advanced exercises)
TRADING_PLATFORM_API_KEY=your_trading_platform_key_here
TRADING_PLATFORM_SECRET=your_trading_platform_secret_here

# Risk management settings
MAX_POSITION_SIZE=1000000
MAX_DAILY_LOSS=50000
VAR_CONFIDENCE_LEVEL=0.95
"""
    
    with open(".env.template", "w") as f:
        f.write(env_template)
    print("✓ Created .env.template")
    
    # Create course configuration
    config = """# Energy Trading Course Configuration
course_name = "Energy Trading Mastery Course"
version = "1.0.0"
author = "Energy Trading Course"
description = "Comprehensive course for energy trading from fundamentals to advanced strategies"

# Course structure
phases = [
    "01_energy_markets_fundamentals",
    "02_statistical_methods",
    "03_algorithmic_trading", 
    "04_machine_learning",
    "05_practical_implementation"
]

# Learning objectives
objectives = [
    "Understand energy market fundamentals",
    "Master statistical analysis techniques",
    "Develop algorithmic trading strategies",
    "Apply machine learning to energy trading",
    "Implement real-world trading solutions"
]

# Prerequisites
prerequisites = [
    "Basic Python programming knowledge",
    "Understanding of basic statistics",
    "Interest in financial markets",
    "Commitment to 15-20 hours per week"
]
"""
    
    with open("course_config.py", "w") as f:
        f.write(config)
    print("✓ Created course_config.py")

def create_utility_scripts():
    """Create utility scripts for the course"""
    print("\nCreating utility scripts...")
    
    # Data download script
    data_script = '''"""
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
'''
    
    with open("scripts/download_data.py", "w") as f:
        f.write(data_script)
    print("✓ Created scripts/download_data.py")
    
    # Course progress tracker
    progress_script = '''"""
Course Progress Tracker for Energy Trading Course
================================================

This script tracks your progress through the course modules.
"""

import json
import os
from datetime import datetime

class CourseProgress:
    def __init__(self):
        self.progress_file = "course_progress.json"
        self.load_progress()
    
    def load_progress(self):
        """Load progress from file"""
        if os.path.exists(self.progress_file):
            with open(self.progress_file, 'r') as f:
                self.progress = json.load(f)
        else:
            self.progress = {
                'start_date': datetime.now().isoformat(),
                'modules_completed': [],
                'exercises_completed': [],
                'current_module': '01_energy_markets_fundamentals',
                'notes': []
            }
    
    def save_progress(self):
        """Save progress to file"""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)
    
    def complete_module(self, module_name):
        """Mark a module as completed"""
        if module_name not in self.progress['modules_completed']:
            self.progress['modules_completed'].append(module_name)
            self.save_progress()
            print(f"✓ Completed module: {module_name}")
    
    def complete_exercise(self, exercise_name):
        """Mark an exercise as completed"""
        if exercise_name not in self.progress['exercises_completed']:
            self.progress['exercises_completed'].append(exercise_name)
            self.save_progress()
            print(f"✓ Completed exercise: {exercise_name}")
    
    def get_progress_summary(self):
        """Get progress summary"""
        total_modules = 24  # Total number of modules
        total_exercises = 50  # Total number of exercises
        
        completed_modules = len(self.progress['modules_completed'])
        completed_exercises = len(self.progress['exercises_completed'])
        
        module_progress = (completed_modules / total_modules) * 100
        exercise_progress = (completed_exercises / total_exercises) * 100
        
        print(f"\\nCOURSE PROGRESS SUMMARY:")
        print(f"Modules completed: {completed_modules}/{total_modules} ({module_progress:.1f}%)")
        print(f"Exercises completed: {completed_exercises}/{total_exercises} ({exercise_progress:.1f}%)")
        print(f"Current module: {self.progress['current_module']}")
        
        return {
            'module_progress': module_progress,
            'exercise_progress': exercise_progress
        }

if __name__ == "__main__":
    tracker = CourseProgress()
    tracker.get_progress_summary()
'''
    
    with open("scripts/track_progress.py", "w") as f:
        f.write(progress_script)
    print("✓ Created scripts/track_progress.py")

def main():
    """Main setup function"""
    print("ENERGY TRADING MASTERY COURSE - SETUP")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("✗ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python version: {sys.version}")
    
    # Create directory structure
    create_directory_structure()
    
    # Install dependencies
    if not install_dependencies():
        print("⚠️  Some dependencies failed to install. Please check manually.")
    
    # Create sample data
    try:
        create_sample_data()
    except Exception as e:
        print(f"⚠️  Error creating sample data: {e}")
    
    # Create configuration files
    create_config_files()
    
    # Create utility scripts
    create_utility_scripts()
    
    print("\n" + "=" * 50)
    print("SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    
    print("\nNEXT STEPS:")
    print("1. Review the README.md file for course overview")
    print("2. Start with Week 1: Introduction to Energy Markets")
    print("3. Run the exercises to practice your skills")
    print("4. Track your progress using scripts/track_progress.py")
    
    print("\nCOURSE STRUCTURE:")
    print("📚 01_energy_markets_fundamentals/ - Market basics and terminology")
    print("📊 02_statistical_methods/ - Quantitative analysis techniques")
    print("🤖 03_algorithmic_trading/ - Automated trading strategies")
    print("🧠 04_machine_learning/ - ML applications in energy trading")
    print("💼 05_practical_implementation/ - Real-world case studies")
    print("📝 exercises/ - Hands-on practice exercises")
    print("📁 data/ - Sample and real market data")
    print("🔧 scripts/ - Utility scripts and tools")
    
    print("\nHappy learning! 🚀")

if __name__ == "__main__":
    main()
