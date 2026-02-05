"""
Utility functions for carbon footprint calculations and suggestions.

PURPOSE:
- Provide helper functions for views
- Generate reduction suggestions
- Calculate statistics
"""

from django.db.models import Avg, Count
from .models import CarbonFootprint

def get_reduction_suggestions(carbon_data):
    """
    Generate personalized reduction suggestions based on user's footprint.
    
    PARAMETERS:
    - carbon_data: CarbonFootprint object
    
    RETURNS:
    - List of dictionaries with suggestion text and potential reduction
    
    LOGIC:
    - Analyze largest emission sources
    - Suggest specific actions with CO2 reduction potential
    - Prioritize high-impact actions
    """
    
    suggestions = []
    
    # Transport suggestions
    if carbon_data.transport_emission > 2000:
        suggestions.append({
            'category': 'Transport',
            'title': 'Reduce Your Travel',
            'suggestions': [
                'Switch to public transport: Can reduce transport emissions by 60-80%',
                'Carpool with colleagues: Reduces individual emissions by 50%',
                'Work from home 2-3 days/week: Reduces transport by 40-60%',
                'Use a bicycle or e-bike for short distances: Zero emissions for cycling',
                'Combine trips to reduce total distance traveled',
            ],
            'potential_reduction': carbon_data.transport_emission * 0.5
        })
    
    # Electricity suggestions
    if carbon_data.electricity_emission > 1500:
        suggestions.append({
            'category': 'Electricity',
            'title': 'Reduce Energy Consumption',
            'suggestions': [
                'Switch to LED bulbs: Reduces lighting energy by 75%',
                'Use natural light during daytime',
                'Install solar panels: Can reduce electricity emissions by 80-100%',
                'Use energy-efficient appliances (5-star rating)',
                'Unplug devices when not in use (standby consumption)',
                'Install a programmable thermostat',
            ],
            'potential_reduction': carbon_data.electricity_emission * 0.4
        })
    
    # Food suggestions
    if carbon_data.food_emission > 1500:
        suggestions.append({
            'category': 'Food',
            'title': 'Change Your Diet',
            'suggestions': [
                'Reduce meat consumption: Meat has highest carbon footprint',
                'Try "Meatless Mondays": Reduces food emissions by 14%',
                'Buy locally-grown vegetables: Reduces transportation emissions',
                'Minimize food waste: Plan meals and store food properly',
                'Reduce dairy consumption: Dairy has significant emissions',
            ],
            'potential_reduction': carbon_data.food_emission * 0.3
        })
    
    # Water suggestions
    if carbon_data.water_emission > 500:
        suggestions.append({
            'category': 'Water Usage',
            'title': 'Conserve Water',
            'suggestions': [
                'Install low-flow showerheads: Reduces water by 25-60%',
                'Fix leaky taps: A dripping tap wastes 5-10L per day',
                'Take shorter showers: 5-min shower uses 25L vs 15-min uses 75L',
                'Rainwater harvesting for gardening',
                'Use full loads in washing machine and dishwasher',
            ],
            'potential_reduction': carbon_data.water_emission * 0.2
        })
    
    # Waste suggestions
    if carbon_data.waste_emission > 500:
        suggestions.append({
            'category': 'Waste Management',
            'title': 'Reduce Waste Generation',
            'suggestions': [
                'Practice 3Rs: Reduce, Reuse, Recycle',
                'Compost organic waste: Reduces waste by 30-40%',
                'Avoid single-use plastics: Use reusable bags and bottles',
                'Buy products with minimal packaging',
                'Donate or sell items instead of throwing them',
            ],
            'potential_reduction': carbon_data.waste_emission * 0.3
        })
    
    return suggestions


def calculate_statistics():
    """
    Calculate platform-wide statistics.
    
    RETURNS:
    - Dictionary with average emissions by level and region
    """
    
    stats = {
        'by_level': {},
        'by_region': {},
        'by_food': {},
    }
    
    # Statistics by emission level
    for level in ['low', 'medium', 'high']:
        records = CarbonFootprint.objects.filter(emission_level=level)
        if records.exists():
            stats['by_level'][level] = {
                'count': records.count(),
                'avg_emission': records.aggregate(Avg('total_emission'))['total_emission__avg'],
            }
    
    # Statistics by region
    for region_code, region_name in CarbonFootprint.REGION_CHOICES:
        records = CarbonFootprint.objects.filter(region=region_code)
        if records.exists():
            stats['by_region'][region_name] = {
                'count': records.count(),
                'avg_emission': records.aggregate(Avg('total_emission'))['total_emission__avg'],
            }
    
    # Statistics by food habit
    for food_code, food_name in CarbonFootprint.FOOD_CHOICES:
        records = CarbonFootprint.objects.filter(food_habit=food_code)
        if records.exists():
            stats['by_food'][food_name] = {
                'count': records.count(),
                'avg_emission': records.aggregate(Avg('total_emission'))['total_emission__avg'],
            }
    
    return stats


def get_emission_level_color(level):
    """Get color code for emission level."""
    colors = {
        'low': '#28A745',  # Green
        'medium': '#FFC107',  # Yellow
        'high': '#DC3545',  # Red
    }
    return colors.get(level, '#6C757D')


def estimate_reduction_potential(carbon_data):
    """
    Calculate potential CO2 reduction if all suggestions are followed.
    
    PARAMETERS:
    - carbon_data: CarbonFootprint object
    
    RETURNS:
    - Dictionary with total and category-wise potential
    """
    
    suggestions = get_reduction_suggestions(carbon_data)
    
    total_potential = 0
    reduction_by_category = {}
    
    for suggestion in suggestions:
        reduction = suggestion.get('potential_reduction', 0)
        total_potential += reduction
        reduction_by_category[suggestion['category']] = reduction
    
    return {
        'total_potential': total_potential,
        'percentage': (total_potential / carbon_data.total_emission * 100) if carbon_data.total_emission > 0 else 0,
        'by_category': reduction_by_category,
    }
