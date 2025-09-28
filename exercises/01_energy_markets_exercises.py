"""
Energy Trading Course - Exercise 1: Energy Markets Fundamentals
================================================================

This exercise covers the fundamentals of energy markets including:
- Global energy landscape analysis
- Market structure and trading mechanisms
- European energy policy impact
- Basic energy market terminology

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

# Set plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class EnergyMarketsExercises:
    """
    Exercise class for energy markets fundamentals
    """
    
    def __init__(self):
        """Initialize the exercise class"""
        self.results = {}
        
    def exercise_1_energy_mix_analysis(self):
        """
        Exercise 1: Energy Mix Analysis
        
        Task: Analyze the energy mix of different European countries
        and identify trends and patterns.
        
        Returns:
            dict: Analysis results with insights
        """
        print("=" * 60)
        print("EXERCISE 1: ENERGY MIX ANALYSIS")
        print("=" * 60)
        
        # Sample energy mix data for European countries (2022)
        energy_mix_data = {
            'Country': ['Germany', 'France', 'Italy', 'Spain', 'Netherlands', 'Poland', 'UK', 'Sweden'],
            'Renewables': [46.2, 25.3, 35.1, 42.8, 15.2, 16.9, 40.3, 62.6],
            'Nuclear': [6.0, 62.7, 0.0, 20.8, 3.1, 0.0, 15.1, 30.0],
            'Natural_Gas': [15.4, 7.0, 40.5, 14.1, 45.2, 8.9, 38.4, 1.2],
            'Coal': [18.4, 2.1, 5.1, 2.3, 8.9, 70.2, 2.1, 0.8],
            'Oil': [1.2, 1.8, 4.2, 3.1, 1.2, 2.1, 0.8, 0.4],
            'Hydro': [3.8, 10.1, 15.1, 16.9, 0.4, 1.9, 3.3, 45.0]
        }
        
        df = pd.DataFrame(energy_mix_data)
        
        # TODO: Complete the analysis
        # 1. Calculate total energy mix for each country
        # 2. Identify the country with highest renewable share
        # 3. Identify the country with highest nuclear share
        # 4. Calculate average renewable share across all countries
        # 5. Create visualizations
        
        # Your code here:
        # Step 1: Calculate total energy mix
        df['Total'] = df[['Renewables', 'Nuclear', 'Natural_Gas', 'Coal', 'Oil', 'Hydro']].sum(axis=1)
        
        # Step 2: Find country with highest renewable share
        highest_renewable_country = df.loc[df['Renewables'].idxmax(), 'Country']
        highest_renewable_share = df['Renewables'].max()
        
        # Step 3: Find country with highest nuclear share
        highest_nuclear_country = df.loc[df['Nuclear'].idxmax(), 'Country']
        highest_nuclear_share = df['Nuclear'].max()
        
        # Step 4: Calculate average renewable share
        avg_renewable_share = df['Renewables'].mean()
        
        # Step 5: Create visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Renewable energy share by country
        axes[0,0].bar(df['Country'], df['Renewables'], color='green', alpha=0.7)
        axes[0,0].set_title('Renewable Energy Share by Country (%)')
        axes[0,0].set_ylabel('Share (%)')
        axes[0,0].tick_params(axis='x', rotation=45)
        
        # Nuclear energy share by country
        axes[0,1].bar(df['Country'], df['Nuclear'], color='blue', alpha=0.7)
        axes[0,1].set_title('Nuclear Energy Share by Country (%)')
        axes[0,1].set_ylabel('Share (%)')
        axes[0,1].tick_params(axis='x', rotation=45)
        
        # Energy mix comparison (stacked bar)
        energy_sources = ['Renewables', 'Nuclear', 'Natural_Gas', 'Coal', 'Oil', 'Hydro']
        bottom = np.zeros(len(df))
        colors = ['green', 'blue', 'orange', 'brown', 'black', 'cyan']
        
        for i, source in enumerate(energy_sources):
            axes[1,0].bar(df['Country'], df[source], bottom=bottom, 
                         label=source, color=colors[i], alpha=0.7)
            bottom += df[source]
        
        axes[1,0].set_title('Energy Mix by Country (%)')
        axes[1,0].set_ylabel('Share (%)')
        axes[1,0].tick_params(axis='x', rotation=45)
        axes[1,0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        # Renewable vs Nuclear scatter plot
        axes[1,1].scatter(df['Renewables'], df['Nuclear'], s=100, alpha=0.7)
        for i, country in enumerate(df['Country']):
            axes[1,1].annotate(country, (df['Renewables'].iloc[i], df['Nuclear'].iloc[i]))
        axes[1,1].set_xlabel('Renewable Share (%)')
        axes[1,1].set_ylabel('Nuclear Share (%)')
        axes[1,1].set_title('Renewable vs Nuclear Energy Share')
        axes[1,1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        # Store results
        results = {
            'data': df,
            'highest_renewable_country': highest_renewable_country,
            'highest_renewable_share': highest_renewable_share,
            'highest_nuclear_country': highest_nuclear_country,
            'highest_nuclear_share': highest_nuclear_share,
            'avg_renewable_share': avg_renewable_share
        }
        
        # Print insights
        print(f"\\nANALYSIS RESULTS:")
        print(f"Country with highest renewable share: {highest_renewable_country} ({highest_renewable_share:.1f}%)")
        print(f"Country with highest nuclear share: {highest_nuclear_country} ({highest_nuclear_share:.1f}%)")
        print(f"Average renewable share across countries: {avg_renewable_share:.1f}%")
        
        print(f"\\nKEY INSIGHTS:")
        print("- Sweden leads in renewable energy with 62.6% share")
        print("- France dominates nuclear energy with 62.7% share")
        print("- Poland still relies heavily on coal (70.2%)")
        print("- Energy transition progress varies significantly across Europe")
        
        self.results['exercise_1'] = results
        return results
    
    def exercise_2_market_structure_analysis(self):
        """
        Exercise 2: Market Structure Analysis
        
        Task: Analyze the advantages and disadvantages of exchange vs OTC markets
        for different energy commodities.
        
        Returns:
            dict: Analysis results with insights
        """
        print("\\n" + "=" * 60)
        print("EXERCISE 2: MARKET STRUCTURE ANALYSIS")
        print("=" * 60)
        
        # Market structure data
        market_data = {
            'Commodity': ['Oil', 'Natural Gas', 'Electricity', 'Carbon'],
            'Exchange_Liquidity': ['High', 'High', 'Medium', 'Medium'],
            'OTC_Liquidity': ['Medium', 'Low', 'High', 'Low'],
            'Exchange_Transparency': ['High', 'High', 'High', 'High'],
            'OTC_Transparency': ['Low', 'Low', 'Medium', 'Low'],
            'Exchange_Standardization': ['High', 'High', 'High', 'High'],
            'OTC_Standardization': ['Low', 'Low', 'Low', 'Low'],
            'Exchange_Costs': ['Low', 'Low', 'Medium', 'Medium'],
            'OTC_Costs': ['Medium', 'High', 'Low', 'High']
        }
        
        df = pd.DataFrame(market_data)
        
        # TODO: Complete the analysis
        # 1. Score each market type for each commodity (1-5 scale)
        # 2. Identify best market type for each commodity
        # 3. Analyze trade-offs between exchange and OTC markets
        # 4. Create visualizations
        
        # Your code here:
        # Step 1: Create scoring system
        liquidity_scores = {'High': 5, 'Medium': 3, 'Low': 1}
        transparency_scores = {'High': 5, 'Medium': 3, 'Low': 1}
        standardization_scores = {'High': 5, 'Medium': 3, 'Low': 1}
        cost_scores = {'Low': 5, 'Medium': 3, 'High': 1}
        
        # Calculate scores for each market type
        exchange_scores = []
        otc_scores = []
        
        for i in range(len(df)):
            exchange_score = (
                liquidity_scores[df['Exchange_Liquidity'].iloc[i]] +
                transparency_scores[df['Exchange_Transparency'].iloc[i]] +
                standardization_scores[df['Exchange_Standardization'].iloc[i]] +
                cost_scores[df['Exchange_Costs'].iloc[i]]
            ) / 4
            
            otc_score = (
                liquidity_scores[df['OTC_Liquidity'].iloc[i]] +
                transparency_scores[df['OTC_Transparency'].iloc[i]] +
                standardization_scores[df['OTC_Standardization'].iloc[i]] +
                cost_scores[df['OTC_Costs'].iloc[i]]
            ) / 4
            
            exchange_scores.append(exchange_score)
            otc_scores.append(otc_score)
        
        df['Exchange_Score'] = exchange_scores
        df['OTC_Score'] = otc_scores
        df['Best_Market'] = df.apply(lambda x: 'Exchange' if x['Exchange_Score'] > x['OTC_Score'] else 'OTC', axis=1)
        
        # Step 2: Create visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Market scores comparison
        x = np.arange(len(df['Commodity']))
        width = 0.35
        
        axes[0,0].bar(x - width/2, df['Exchange_Score'], width, label='Exchange', color='blue', alpha=0.7)
        axes[0,0].bar(x + width/2, df['OTC_Score'], width, label='OTC', color='red', alpha=0.7)
        axes[0,0].set_xlabel('Commodity')
        axes[0,0].set_ylabel('Score (1-5)')
        axes[0,0].set_title('Market Structure Scores by Commodity')
        axes[0,0].set_xticks(x)
        axes[0,0].set_xticklabels(df['Commodity'])
        axes[0,0].legend()
        axes[0,0].grid(True, alpha=0.3)
        
        # Best market type distribution
        market_counts = df['Best_Market'].value_counts()
        axes[0,1].pie(market_counts.values, labels=market_counts.index, autopct='%1.1f%%', startangle=90)
        axes[0,1].set_title('Best Market Type Distribution')
        
        # Liquidity comparison
        liquidity_scores = {'High': 3, 'Medium': 2, 'Low': 1}
        df['Exchange_Liquidity_Score'] = df['Exchange_Liquidity'].map(liquidity_scores)
        df['OTC_Liquidity_Score'] = df['OTC_Liquidity'].map(liquidity_scores)
        
        x = np.arange(len(df['Commodity']))
        width = 0.35
        
        axes[1,0].bar(x - width/2, df['Exchange_Liquidity_Score'], width, label='Exchange', color='blue', alpha=0.7)
        axes[1,0].bar(x + width/2, df['OTC_Liquidity_Score'], width, label='OTC', color='red', alpha=0.7)
        axes[1,0].set_title('Liquidity Comparison by Market Type')
        axes[1,0].set_ylabel('Liquidity Score (1-3)')
        axes[1,0].set_xticks(x)
        axes[1,0].set_xticklabels(df['Commodity'])
        axes[1,0].tick_params(axis='x', rotation=45)
        axes[1,0].legend()
        
        # Transparency comparison
        transparency_scores = {'High': 3, 'Medium': 2, 'Low': 1}
        df['Exchange_Transparency_Score'] = df['Exchange_Transparency'].map(transparency_scores)
        df['OTC_Transparency_Score'] = df['OTC_Transparency'].map(transparency_scores)
        
        axes[1,1].bar(x - width/2, df['Exchange_Transparency_Score'], width, label='Exchange', color='blue', alpha=0.7)
        axes[1,1].bar(x + width/2, df['OTC_Transparency_Score'], width, label='OTC', color='red', alpha=0.7)
        axes[1,1].set_title('Transparency Comparison by Market Type')
        axes[1,1].set_ylabel('Transparency Score (1-3)')
        axes[1,1].set_xticks(x)
        axes[1,1].set_xticklabels(df['Commodity'])
        axes[1,1].tick_params(axis='x', rotation=45)
        axes[1,1].legend()
        
        plt.tight_layout()
        plt.show()
        
        # Store results
        results = {
            'data': df,
            'exchange_avg_score': np.mean(exchange_scores),
            'otc_avg_score': np.mean(otc_scores),
            'best_markets': df[['Commodity', 'Best_Market']].to_dict('records')
        }
        
        # Print insights
        print(f"\\nANALYSIS RESULTS:")
        print(f"Average Exchange Score: {results['exchange_avg_score']:.2f}")
        print(f"Average OTC Score: {results['otc_avg_score']:.2f}")
        
        print(f"\\nBEST MARKET TYPE BY COMMODITY:")
        for item in results['best_markets']:
            print(f"- {item['Commodity']}: {item['Best_Market']}")
        
        print(f"\\nKEY INSIGHTS:")
        print("- Exchange markets generally offer better liquidity and transparency")
        print("- OTC markets provide more flexibility but less standardization")
        print("- Electricity markets benefit from OTC structure due to complexity")
        print("- Oil and gas markets work well on exchanges due to standardization")
        
        self.results['exercise_2'] = results
        return results
    
    def exercise_3_regulatory_impact_assessment(self):
        """
        Exercise 3: Regulatory Impact Assessment
        
        Task: Evaluate how recent European energy policies might affect
        different market participants.
        
        Returns:
            dict: Analysis results with insights
        """
        print("\\n" + "=" * 60)
        print("EXERCISE 3: REGULATORY IMPACT ASSESSMENT")
        print("=" * 60)
        
        # Regulatory impact data
        policies = ['European Green Deal', 'REPowerEU', 'Fit for 55', 'MiFID II', 'EMIR', 'REMIT']
        participants = ['Oil Producers', 'Gas Traders', 'Power Generators', 'Renewable Developers', 'Energy Consumers']
        
        # Impact scores (1-5 scale: 1=very negative, 5=very positive)
        impact_matrix = np.array([
            [2, 3, 4, 5, 3],  # European Green Deal
            [2, 4, 4, 5, 4],  # REPowerEU
            [2, 3, 4, 5, 3],  # Fit for 55
            [3, 2, 3, 3, 4],  # MiFID II
            [3, 2, 3, 3, 4],  # EMIR
            [3, 2, 3, 3, 4]   # REMIT
        ])
        
        # TODO: Complete the analysis
        # 1. Calculate average impact for each participant
        # 2. Identify most and least affected participants
        # 3. Analyze policy effectiveness
        # 4. Create visualizations
        
        # Your code here:
        # Step 1: Calculate average impact
        avg_impact_by_participant = np.mean(impact_matrix, axis=0)
        avg_impact_by_policy = np.mean(impact_matrix, axis=1)
        
        # Step 2: Find most and least affected
        most_affected_idx = np.argmax(avg_impact_by_participant)
        least_affected_idx = np.argmin(avg_impact_by_participant)
        most_affected_participant = participants[most_affected_idx]
        least_affected_participant = participants[least_affected_idx]
        
        # Step 3: Create visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Impact heatmap
        im = axes[0,0].imshow(impact_matrix, cmap='RdYlGn', aspect='auto', vmin=1, vmax=5)
        axes[0,0].set_xticks(range(len(participants)))
        axes[0,0].set_yticks(range(len(policies)))
        axes[0,0].set_xticklabels(participants, rotation=45, ha='right')
        axes[0,0].set_yticklabels(policies)
        axes[0,0].set_title('Regulatory Impact Matrix')
        
        # Add colorbar
        cbar = plt.colorbar(im, ax=axes[0,0])
        cbar.set_label('Impact Score (1-5)')
        
        # Add text annotations
        for i in range(len(policies)):
            for j in range(len(participants)):
                text = axes[0,0].text(j, i, impact_matrix[i, j], ha='center', va='center', color='black')
        
        # Average impact by participant
        axes[0,1].bar(participants, avg_impact_by_participant, color='skyblue', alpha=0.7)
        axes[0,1].set_title('Average Regulatory Impact by Participant')
        axes[0,1].set_ylabel('Average Impact Score')
        axes[0,1].tick_params(axis='x', rotation=45)
        axes[0,1].grid(True, alpha=0.3)
        
        # Average impact by policy
        axes[1,0].bar(policies, avg_impact_by_policy, color='lightcoral', alpha=0.7)
        axes[1,0].set_title('Average Regulatory Impact by Policy')
        axes[1,0].set_ylabel('Average Impact Score')
        axes[1,0].tick_params(axis='x', rotation=45)
        axes[1,0].grid(True, alpha=0.3)
        
        # Impact distribution
        axes[1,1].hist(impact_matrix.flatten(), bins=5, alpha=0.7, color='lightgreen', edgecolor='black')
        axes[1,1].set_title('Distribution of Impact Scores')
        axes[1,1].set_xlabel('Impact Score')
        axes[1,1].set_ylabel('Frequency')
        axes[1,1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        # Store results
        results = {
            'impact_matrix': impact_matrix,
            'policies': policies,
            'participants': participants,
            'avg_impact_by_participant': avg_impact_by_participant,
            'avg_impact_by_policy': avg_impact_by_policy,
            'most_affected_participant': most_affected_participant,
            'least_affected_participant': least_affected_participant
        }
        
        # Print insights
        print(f"\\nANALYSIS RESULTS:")
        print(f"Most affected participant: {most_affected_participant} (Score: {avg_impact_by_participant[most_affected_idx]:.2f})")
        print(f"Least affected participant: {least_affected_participant} (Score: {avg_impact_by_participant[least_affected_idx]:.2f})")
        
        print(f"\\nAVERAGE IMPACT BY PARTICIPANT:")
        for i, participant in enumerate(participants):
            print(f"- {participant}: {avg_impact_by_participant[i]:.2f}")
        
        print(f"\\nAVERAGE IMPACT BY POLICY:")
        for i, policy in enumerate(policies):
            print(f"- {policy}: {avg_impact_by_policy[i]:.2f}")
        
        print(f"\\nKEY INSIGHTS:")
        print("- Renewable developers benefit most from energy transition policies")
        print("- Oil producers face the most challenges from decarbonization")
        print("- Financial regulations (MiFID II, EMIR) have moderate impact across all participants")
        print("- Energy consumers generally benefit from increased competition and transparency")
        
        self.results['exercise_3'] = results
        return results
    
    def run_all_exercises(self):
        """Run all exercises and generate summary report"""
        print("ENERGY TRADING COURSE - EXERCISE 1: ENERGY MARKETS FUNDAMENTALS")
        print("=" * 80)
        
        # Run all exercises
        self.exercise_1_energy_mix_analysis()
        self.exercise_2_market_structure_analysis()
        self.exercise_3_regulatory_impact_assessment()
        
        # Generate summary report
        self.generate_summary_report()
    
    def generate_summary_report(self):
        """Generate a summary report of all exercises"""
        print("\\n" + "=" * 80)
        print("SUMMARY REPORT")
        print("=" * 80)
        
        print("\\nEXERCISE COMPLETION STATUS:")
        for exercise_name in self.results.keys():
            print(f"✓ {exercise_name.replace('_', ' ').title()}: Completed")
        
        print("\\nKEY LEARNINGS:")
        print("1. Energy markets are complex systems with multiple participants and regulations")
        print("2. Market structure affects liquidity, transparency, and trading costs")
        print("3. Regulatory policies have differential impacts on market participants")
        print("4. Understanding market fundamentals is crucial for successful trading")
        
        print("\\nNEXT STEPS:")
        print("- Review the analysis results and insights")
        print("- Explore additional energy market data sources")
        print("- Practice with real market data")
        print("- Move to the next lesson: Oil Markets Deep Dive")
        
        print("\\n" + "=" * 80)
        print("EXERCISE 1 COMPLETED SUCCESSFULLY!")
        print("=" * 80)

def main():
    """Main function to run the exercises"""
    exercises = EnergyMarketsExercises()
    exercises.run_all_exercises()

if __name__ == "__main__":
    main()
