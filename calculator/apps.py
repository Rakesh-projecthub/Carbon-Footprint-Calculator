from django.apps import AppConfig

class CalculatorConfig(AppConfig):
    """
    Configuration for Calculator app.
    
    PURPOSE:
    - Register the app with Django
    - Set default auto field type
    - Define app display name
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'calculator'
    verbose_name = 'Carbon Footprint Calculator'
