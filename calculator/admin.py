from django.contrib import admin
from .models import CarbonFootprint, EmissionEstimate

@admin.register(CarbonFootprint)
class CarbonFootprintAdmin(admin.ModelAdmin):
    """
    Admin configuration for CarbonFootprint model.
    
    PURPOSE:
    - Allow admins to view, edit, and delete carbon calculations
    - Filter records by user, date, and emission level
    - Display summary information
    """
    
    list_display = [
        'id',
        'user',
        'creation_date',
        'total_emission',
        'emission_level',
        'region',
        'food_habit',
    ]
    
    list_filter = [
        'emission_level',
        'region',
        'food_habit',
        'creation_date',
    ]
    
    search_fields = [
        'user__username',
        'user__email',
        'id',
    ]
    
    readonly_fields = [
        'transport_emission',
        'electricity_emission',
        'food_emission',
        'water_emission',
        'waste_emission',
        'total_emission',
        'emission_level',
        'creation_date',
        'updated_date',
    ]
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'creation_date', 'updated_date')
        }),
        ('Location & Region', {
            'fields': ('region', 'house_type')
        }),
        ('Transport Data', {
            'fields': ('transport_km', 'transport_type', 'transport_emission'),
            'classes': ('collapse',)
        }),
        ('Electricity Data', {
            'fields': ('electricity_units', 'electricity_emission'),
            'classes': ('collapse',)
        }),
        ('Food & Diet', {
            'fields': ('food_habit', 'food_emission'),
            'classes': ('collapse',)
        }),
        ('Water Usage', {
            'fields': ('water_usage', 'water_emission'),
            'classes': ('collapse',)
        }),
        ('Waste Management', {
            'fields': ('waste_generation', 'waste_emission'),
            'classes': ('collapse',)
        }),
        ('Calculated Results', {
            'fields': ('total_emission', 'emission_level'),
            'classes': ('wide',)
        }),
    )
    
    def has_add_permission(self, request):
        # Prevent direct admin creation (should be created through form)
        return False


@admin.register(EmissionEstimate)
class EmissionEstimateAdmin(admin.ModelAdmin):
    """
    Admin configuration for EmissionEstimate model.
    
    PURPOSE:
    - Manage default estimates for regions
    - Allow updates to average values
    """
    
    list_display = [
        'region',
        'avg_transport_km',
        'avg_electricity_units',
        'avg_waste_kg',
    ]
    
    fields = [
        'region',
        'avg_transport_km',
        'avg_electricity_units',
        'avg_waste_kg',
    ]
    
    def get_readonly_fields(self, request, obj=None):
        # Make all fields editable
        return []
