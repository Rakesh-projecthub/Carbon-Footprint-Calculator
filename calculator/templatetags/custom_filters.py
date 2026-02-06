"""
Custom Django template filters for calculations.

These filters allow mathematical operations in templates.
"""

from django import template

register = template.Library()


@register.filter
def multiply(value, arg):
    """
    Multiply the value by argument.
    
    Usage: {{ value|multiply:100 }}
    """
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def divide(value, arg):
    """
    Divide the value by argument.
    
    Usage: {{ value|divide:10 }}
    """
    try:
        return float(value) / float(arg)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0


@register.filter
def subtract(value, arg):
    """
    Subtract argument from the value.
    
    Usage: {{ value|subtract:100 }}
    """
    try:
        return float(value) - float(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def percentage(value, total):
    """
    Calculate percentage of value from total.
    
    Usage: {{ value|percentage:total }}
    """
    try:
        if float(total) == 0:
            return 0
        return (float(value) / float(total)) * 100
    except (ValueError, TypeError):
        return 0


@register.filter
def max_emission(carbon_data):
    """
    Get the emission category with the highest value.
    
    Usage: {{ carbon_data|max_emission }}
    
    Returns the category name with the highest emission value.
    """
    try:
        emissions = {
            'Transport': carbon_data.transport_emission,
            'Electricity': carbon_data.electricity_emission,
            'Food': carbon_data.food_emission,
            'Water': carbon_data.water_emission,
            'Waste': carbon_data.waste_emission,
        }
        max_category = max(emissions, key=emissions.get)
        return max_category
    except (AttributeError, ValueError):
        return 'N/A'
