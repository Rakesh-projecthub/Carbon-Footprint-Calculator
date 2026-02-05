from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
import datetime

class CarbonFootprint(models.Model):
    """
    Model to store carbon footprint calculations for each user.
    
    PURPOSE:
    - Store all user carbon calculations with timestamps
    - Maintain history for trend analysis
    - Calculate total emissions from different sources
    
    FIELDS:
    - user: Links to Django User model (one-to-many)
    - region: Urban/Rural/Semi-Urban region type
    - transport_km: Weekly kilometers traveled
    - transport_type: Type of vehicle used
    - electricity_units: Monthly electricity consumption
    - house_type: Type of house/building
    - food_habit: Vegetarian/Non-Veg/Mixed diet
    - water_usage: Low/Medium/High water consumption
    - waste_generation: Estimated waste in kg per week
    - total_emission: Calculated total CO2 in kg/year
    - creation_date: When the record was created
    """
    
    REGION_CHOICES = [
        ('urban', 'Urban'),
        ('semi_urban', 'Semi-Urban'),
        ('rural', 'Rural'),
    ]
    
    TRANSPORT_CHOICES = [
        ('bicycle', 'Bicycle'),
        ('two_wheeler', 'Two-Wheeler'),
        ('car', 'Car'),
        ('public', 'Public Transport'),
        ('mixed', 'Mixed Transport'),
    ]
    
    HOUSE_CHOICES = [
        ('small', 'Small House (<500 sqft)'),
        ('medium', 'Medium House (500-1000 sqft)'),
        ('large', 'Large House (>1000 sqft)'),
        ('apartment', 'Apartment'),
    ]
    
    FOOD_CHOICES = [
        ('vegetarian', 'Vegetarian'),
        ('non_veg', 'Non-Vegetarian'),
        ('mixed', 'Mixed'),
    ]
    
    WATER_CHOICES = [
        ('low', 'Low (2-3 hours/day)'),
        ('medium', 'Medium (4-6 hours/day)'),
        ('high', 'High (>6 hours/day)'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carbon_footprints')
    region = models.CharField(max_length=20, choices=REGION_CHOICES)
    transport_km = models.FloatField(validators=[MinValueValidator(0)])
    transport_type = models.CharField(max_length=20, choices=TRANSPORT_CHOICES)
    electricity_units = models.FloatField(validators=[MinValueValidator(0)])
    house_type = models.CharField(max_length=20, choices=HOUSE_CHOICES)
    food_habit = models.CharField(max_length=20, choices=FOOD_CHOICES)
    water_usage = models.CharField(max_length=20, choices=WATER_CHOICES)
    waste_generation = models.FloatField(validators=[MinValueValidator(0)])  # kg per week
    
    # Calculated fields
    transport_emission = models.FloatField(default=0)  # kg CO2/year
    electricity_emission = models.FloatField(default=0)  # kg CO2/year
    food_emission = models.FloatField(default=0)  # kg CO2/year
    water_emission = models.FloatField(default=0)  # kg CO2/year
    waste_emission = models.FloatField(default=0)  # kg CO2/year
    total_emission = models.FloatField(default=0)  # kg CO2/year
    
    emission_level = models.CharField(
        max_length=20,
        choices=[
            ('low', 'Low (<3000 kg CO2/year)'),
            ('medium', 'Medium (3000-6000 kg CO2/year)'),
            ('high', 'High (>6000 kg CO2/year)'),
        ],
        default='medium'
    )
    
    creation_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-creation_date']
        verbose_name = 'Carbon Footprint'
        verbose_name_plural = 'Carbon Footprints'
    
    def __str__(self):
        return f"{self.user.username} - {self.creation_date.date()} - {self.total_emission:.2f} kg CO2"
    
    def get_emission_level_display(self):
        """Get display name for emission level."""
        levels = {
            'low': 'Low (<3000 kg CO2/year)',
            'medium': 'Medium (3000-6000 kg CO2/year)',
            'high': 'High (>6000 kg CO2/year)',
        }
        return levels.get(self.emission_level, 'Unknown')
    
    def calculate_emissions(self):
        """
        Calculate emissions for each category based on user inputs.
        Uses real-world Indian average emission factors.
        
        EMISSION FACTORS (kg CO2/unit):
        - Transport: Based on vehicle type and distance
        - Electricity: 0.75 kg CO2 per kWh (Indian average)
        - Food: 2.5-5.5 kg CO2 per day
        - Water: 0.4 kg CO2 per unit (1000L)
        - Waste: 0.5 kg CO2 per kg
        """
        # Transport emissions (52 weeks in a year)
        transport_factor = {
            'bicycle': 0,
            'two_wheeler': 0.05,
            'car': 0.2,
            'public': 0.03,
            'mixed': 0.1,
        }
        self.transport_emission = self.transport_km * 52 * transport_factor.get(self.transport_type, 0.1)
        
        # Electricity emissions (52 weeks in a year)
        self.electricity_emission = self.electricity_units * 52 * 0.75
        
        # Food emissions (365 days in a year)
        food_factor = {
            'vegetarian': 2.5,
            'non_veg': 5.5,
            'mixed': 4.0,
        }
        self.food_emission = food_factor.get(self.food_habit, 4.0) * 365
        
        # Water emissions (52 weeks in a year)
        water_factor = {
            'low': 50,
            'medium': 100,
            'high': 150,
        }
        self.water_emission = water_factor.get(self.water_usage, 100) * 0.4
        
        # Waste emissions (52 weeks in a year)
        self.waste_emission = self.waste_generation * 52 * 0.5
        
        # Apply region multiplier
        region_multiplier = {
            'urban': 1.1,
            'semi_urban': 1.0,
            'rural': 0.85,
        }
        multiplier = region_multiplier.get(self.region, 1.0)
        
        # Calculate total
        self.total_emission = (
            self.transport_emission +
            self.electricity_emission +
            self.food_emission +
            self.water_emission +
            self.waste_emission
        ) * multiplier
        
        # Determine emission level
        if self.total_emission < 3000:
            self.emission_level = 'low'
        elif self.total_emission < 6000:
            self.emission_level = 'medium'
        else:
            self.emission_level = 'high'
        
        return self.total_emission


class EmissionEstimate(models.Model):
    """
    Model for storing default estimates for regions.
    Used when users don't know exact values.
    
    PURPOSE:
    - Provide quick estimates for new users
    - Store average values for different regions
    """
    
    region = models.CharField(max_length=20, unique=True)
    avg_transport_km = models.FloatField()
    avg_electricity_units = models.FloatField()
    avg_waste_kg = models.FloatField()
    
    def __str__(self):
        return f"Estimate for {self.region}"
