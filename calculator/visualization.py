"""
Visualization utilities for carbon footprint data.

PURPOSE:
- Generate charts and graphs for user emissions
- Create visual comparisons and insights
- Export images for web display
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import os
from django.conf import settings

def generate_pie_chart(carbon_data, user_id):
    """
    Generate pie chart for category-wise emissions.
    
    PARAMETERS:
    - carbon_data: CarbonFootprint object with emission calculations
    - user_id: User ID for unique filename
    
    RETURNS:
    - Filename of generated image
    """
    
    categories = ['Transport', 'Electricity', 'Food', 'Water', 'Waste']
    emissions = [
        carbon_data.transport_emission,
        carbon_data.electricity_emission,
        carbon_data.food_emission,
        carbon_data.water_emission,
        carbon_data.waste_emission,
    ]
    
    # Filter out zero values for cleaner chart
    filtered_categories = []
    filtered_emissions = []
    for cat, emis in zip(categories, emissions):
        if emis > 0:
            filtered_categories.append(cat)
            filtered_emissions.append(emis)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 8))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    
    wedges, texts, autotexts = ax.pie(
        filtered_emissions,
        labels=filtered_categories,
        autopct='%1.1f%%',
        colors=colors[:len(filtered_categories)],
        startangle=90,
        explode=[0.05] * len(filtered_categories)
    )
    
    # Enhance text
    for text in texts:
        text.set_fontsize(12)
        text.set_weight('bold')
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(11)
        autotext.set_weight('bold')
    
    ax.set_title(f'Carbon Footprint Breakdown\nTotal: {carbon_data.total_emission:.2f} kg CO2/year', 
                 fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    # Save file
    filename = f'visualization_pie_{user_id}_{carbon_data.id}.png'
    filepath = os.path.join(settings.MEDIA_ROOT, 'charts', filename)
    
    # Create directory if not exists
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    plt.savefig(filepath, dpi=100, bbox_inches='tight')
    plt.close()
    
    return filename


def generate_comparison_bar_chart(carbon_data, user_id):
    """
    Generate bar chart comparing emission categories.
    
    PARAMETERS:
    - carbon_data: CarbonFootprint object
    - user_id: User ID for unique filename
    
    RETURNS:
    - Filename of generated image
    """
    
    categories = ['Transport', 'Electricity', 'Food', 'Water', 'Waste']
    emissions = [
        carbon_data.transport_emission,
        carbon_data.electricity_emission,
        carbon_data.food_emission,
        carbon_data.water_emission,
        carbon_data.waste_emission,
    ]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    
    bars = ax.bar(categories, emissions, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.0f}',
                ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    ax.set_ylabel('CO2 Emissions (kg/year)', fontsize=12, fontweight='bold')
    ax.set_title('Emission by Category', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    filename = f'visualization_bar_{user_id}_{carbon_data.id}.png'
    filepath = os.path.join(settings.MEDIA_ROOT, 'charts', filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    plt.savefig(filepath, dpi=100, bbox_inches='tight')
    plt.close()
    
    return filename


def generate_trend_chart(carbon_records):
    """
    Generate trend chart for user's historical emissions.
    
    PARAMETERS:
    - carbon_records: QuerySet of CarbonFootprint records
    
    RETURNS:
    - Filename of generated image
    """
    
    if not carbon_records.exists():
        return None
    
    dates = [record.creation_date.strftime('%Y-%m-%d') for record in carbon_records]
    emissions = [record.total_emission for record in carbon_records]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.plot(dates, emissions, marker='o', linewidth=2, markersize=8, color='#FF6B6B')
    ax.fill_between(range(len(dates)), emissions, alpha=0.3, color='#FF6B6B')
    
    ax.set_ylabel('Total CO2 Emissions (kg/year)', fontsize=12, fontweight='bold')
    ax.set_title('Your Carbon Footprint Trend', fontsize=14, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, linestyle='--')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    filename = f'visualization_trend_{carbon_records.first().user.id}.png'
    filepath = os.path.join(settings.MEDIA_ROOT, 'charts', filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    plt.savefig(filepath, dpi=100, bbox_inches='tight')
    plt.close()
    
    return filename
