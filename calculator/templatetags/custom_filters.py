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
