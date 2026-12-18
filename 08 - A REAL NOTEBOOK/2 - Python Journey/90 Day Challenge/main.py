"""
🏔️ Project: Algerian Hydroinformatics Challenge
📅 Start Date: January 2026
🎯 Goal: Water resources data analysis for Algeria
👨‍🎓 Developer: Water Resources Engineer + Programmer
"""

print("=" * 70)
print("🚀 90 Days Hydroinformatics Challenge - Day 1")
print("=" * 70)

# 1. Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime

# 2. Verify installations
print("📦 Library Verification:")
print(f"• pandas: {pd.__version__}")
print(f"• matplotlib: {plt.matplotlib.__version__}")
print(f"• numpy: {np.__version__}")

# 3. Create project structure
def create_project_structure():
    """Create folder structure for the project"""
    folders = ['data', 'notebooks', 'src', 'outputs', 'docs', 'reports']
    
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✅ Created folder: {folder}")
        else:
            print(f"📁 Folder exists: {folder}")

# 4. Algerian rainfall data generator
def generate_rainfall_data():
    """Generate simulated rainfall data for Algerian cities"""
    
    # Annual rainfall averages for Algerian cities (mm/year)
    algerian_cities = {
        'Algiers': 600,
        'Oran': 350,
        'Constantine': 500,
        'Bejaia': 800,
        'Annaba': 700,
        'Tlemcen': 400,
        'Batna': 300,
        'Setif': 550,
        'Blida': 650,
        'Mostaganem': 380
    }
    
    data = []
    for city, annual_rain in algerian_cities.items():
        for month in range(1, 13):
            # Seasonal rainfall distribution
            if month in [12, 1, 2]:  # Winter
                monthly_rain = annual_rain * 0.15 + np.random.normal(0, 10)
            elif month in [6, 7, 8]:  # Summer
                monthly_rain = annual_rain * 0.05 + np.random.normal(0, 5)
            else:  # Spring/Autumn
                monthly_rain = annual_rain * 0.08 + np.random.normal(0, 8)
            
            # Determine season
            if month in [12, 1, 2]:
                season = 'Winter'
            elif month in [3, 4, 5]:
                season = 'Spring'
            elif month in [6, 7, 8]:
                season = 'Summer'
            else:
                season = 'Autumn'
            
            data.append({
                'city': city,
                'month': month,
                'rainfall_mm': max(0, round(monthly_rain, 1)),
                'season': season,
                'year': 2025  # Base year
            })
    
    return pd.DataFrame(data)

# 5. Basic hydrological calculations
def calculate_hydrological_metrics(df):
    """Calculate basic hydrological metrics"""
    
    metrics = {}
    
    # Total annual rainfall per city
    annual_totals = df.groupby('city')['rainfall_mm'].sum()
    metrics['annual_totals'] = annual_totals
    
    # Monthly averages
    monthly_avg = df.groupby('month')['rainfall_mm'].mean()
    metrics['monthly_avg'] = monthly_avg
    
    # Seasonal analysis
    seasonal_avg = df.groupby('season')['rainfall_mm'].mean()
    metrics['seasonal_avg'] = seasonal_avg
    
    # Rainy vs Dry months (threshold: 50mm)
    rainy_months = df[df['rainfall_mm'] > 50]['month'].unique()
    dry_months = df[df['rainfall_mm'] <= 50]['month'].unique()
    
    metrics['rainy_months'] = rainy_months
    metrics['dry_months'] = dry_months
    
    return metrics

# 6. Visualization functions
def create_rainfall_plots(df, metrics):
    """Create comprehensive rainfall visualizations"""
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Algerian Rainfall Analysis - Hydroinformatics Project', 
                 fontsize=16, fontweight='bold', y=1.02)
    
    # Plot 1: Monthly rainfall by city (heatmap style)
    pivot_data = df.pivot_table(values='rainfall_mm', index='city', columns='month', aggfunc='mean')
    im = axes[0, 0].imshow(pivot_data.values, cmap='Blues', aspect='auto')
    axes[0, 0].set_title('Monthly Rainfall by City (mm)')
    axes[0, 0].set_xlabel('Month')
    axes[0, 0].set_ylabel('City')
    axes[0, 0].set_xticks(range(12))
    axes[0, 0].set_xticklabels(range(1, 13))
    axes[0, 0].set_yticks(range(len(pivot_data.index)))
    axes[0, 0].set_yticklabels(pivot_data.index, fontsize=9)
    plt.colorbar(im, ax=axes[0, 0])
    
    # Plot 2: Annual totals per city
    cities = metrics['annual_totals'].index
    totals = metrics['annual_totals'].values
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(cities)))
    axes[0, 1].barh(cities, totals, color=colors, edgecolor='black')
    axes[0, 1].set_title('Annual Rainfall Totals by City')
    axes[0, 1].set_xlabel('Annual Rainfall (mm)')
    axes[0, 1].grid(True, axis='x', alpha=0.3)
    
    # Plot 3: Monthly average pattern
    months = list(range(1, 13))
    monthly_rain = metrics['monthly_avg'].values
    axes[1, 0].plot(months, monthly_rain, marker='o', linewidth=2, color='green')
    axes[1, 0].fill_between(months, monthly_rain, alpha=0.3, color='green')
    axes[1, 0].set_title('National Monthly Rainfall Pattern')
    axes[1, 0].set_xlabel('Month')
    axes[1, 0].set_ylabel('Average Rainfall (mm)')
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].set_xticks(months)
    
    # Plot 4: Seasonal comparison
    seasons = metrics['seasonal_avg'].index
    seasonal_rain = metrics['seasonal_avg'].values
    axes[1, 1].bar(seasons, seasonal_rain, color=['blue', 'green', 'red', 'orange'])
    axes[1, 1].set_title('Average Rainfall by Season')
    axes[1, 1].set_ylabel('Average Rainfall (mm)')
    axes[1, 1].grid(True, axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig

# 7. Main execution
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🏗️  Creating Project Structure...")
    print("=" * 70)
    
    create_project_structure()
    
    print("\n" + "=" * 70)
    print("🌧️  Generating Rainfall Data...")
    print("=" * 70)
    
    # Generate and save data
    rainfall_df = generate_rainfall_data()
    
    # Save to CSV
    rainfall_df.to_csv('data/algeria_rainfall.csv', index=False, encoding='utf-8')
    print(f"✅ Saved {len(rainfall_df)} records to: data/algeria_rainfall.csv")
    
    # Calculate metrics
    print("\n📊 Calculating Hydrological Metrics...")
    metrics = calculate_hydrological_metrics(rainfall_df)
    
    # Display basic statistics
    print(f"\n📈 Basic Statistics:")
    print(f"• Number of cities: {rainfall_df['city'].nunique()}")
    print(f"• Total records: {len(rainfall_df)}")
    print(f"• Date range: {rainfall_df['month'].min()}/2025 - {rainfall_df['month'].max()}/2025")
    print(f"• Average monthly rainfall: {rainfall_df['rainfall_mm'].mean():.1f} mm")
    print(f"• Maximum rainfall: {rainfall_df['rainfall_mm'].max():.1f} mm")
    print(f"• Minimum rainfall: {rainfall_df['rainfall_mm'].min():.1f} mm")
    
    # Create visualizations
    print("\n🎨 Creating Visualizations...")
    fig = create_rainfall_plots(rainfall_df, metrics)
    
    # Save plots
    plt.savefig('outputs/algeria_rainfall_analysis.png', dpi=300, bbox_inches='tight')
    plt.savefig('outputs/algeria_rainfall_analysis.pdf', bbox_inches='tight')
    print(f"✅ Saved plots to: outputs/algeria_rainfall_analysis.png/pdf")
    
    # Show plot
    plt.show()
    
    # Generate report
    print("\n" + "=" * 70)
    print("📋 HYDROLOGICAL ANALYSIS REPORT")
    print("=" * 70)
    
    print("\n🔬 Key Findings:")
    print(f"1. Driest city: {metrics['annual_totals'].idxmin()} ({metrics['annual_totals'].min():.0f} mm/year)")
    print(f"2. Wettest city: {metrics['annual_totals'].idxmax()} ({metrics['annual_totals'].max():.0f} mm/year)")
    print(f"3. Rainiest season: {metrics['seasonal_avg'].idxmax()} ({metrics['seasonal_avg'].max():.1f} mm/month)")
    print(f"4. Driest season: {metrics['seasonal_avg'].idxmin()} ({metrics['seasonal_avg'].min():.1f} mm/month)")
    
    print(f"\n🌦️  Rainy months (>50mm): {sorted(metrics['rainy_months'])}")
    print(f"☀️  Dry months (≤50mm): {sorted(metrics['dry_months'])}")
    
    print("\n" + "=" * 70)
    print("🎉 DAY 1 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    
    print("\n📁 PROJECT STRUCTURE CREATED:")
    print("├── data/                    # Rainfall data files")
    print("├── notebooks/               # Jupyter notebooks")
    print("├── src/                     # Source code")
    print("├── outputs/                 # Plots and results")
    print("├── docs/                    # Documentation")
    print("└── reports/                 # Analysis reports")
    
    print("\n🚀 NEXT STEPS FOR DAY 2:")
    print("1. Review the generated plots and data")
    print("2. Modify city rainfall values in generate_rainfall_data()")
    print("3. Add your hometown to the cities dictionary")
    print("4. Create a simple Jupyter notebook for exploration")
    
    print("\n💡 HYDROLOGY TIP:")
    print("In Algeria, rainfall varies significantly:")
    print("- Coastal regions: 400-800 mm/year")
    print("- Highlands: 300-600 mm/year")
    print("- Sahara: <100 mm/year")
    
    print(f"\n📅 Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🔥 90 Days Challenge - DAY 1 ✅")