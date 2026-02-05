from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import CarbonFootprint

class UserRegistrationForm(UserCreationForm):
    """
    Form for user registration.
    
    PURPOSE:
    - Validate and create new user accounts
    - Handle password confirmation
    - Ensure password strength
    """
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Choose a username'
        })
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email already registered!')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class CarbonFootprintForm(forms.ModelForm):
    """
    Form for carbon footprint calculation input.
    
    PURPOSE:
    - Collect user data for carbon calculation
    - Validate input ranges
    - Provide user-friendly interface
    """
    
    use_estimates = forms.BooleanField(
        required=False,
        label='Use estimates for my region?',
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )
    
    class Meta:
        model = CarbonFootprint
        fields = [
            'region',
            'transport_km',
            'transport_type',
            'electricity_units',
            'house_type',
            'food_habit',
            'water_usage',
            'waste_generation',
        ]
        widgets = {
            'region': forms.Select(attrs={
                'class': 'form-control',
                'id': 'region-select'
            }),
            'transport_km': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 50',
                'step': '0.1',
                'min': '0'
            }),
            'transport_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'electricity_units': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Monthly units (kWh)',
                'step': '0.1',
                'min': '0'
            }),
            'house_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'food_habit': forms.Select(attrs={
                'class': 'form-control'
            }),
            'water_usage': forms.Select(attrs={
                'class': 'form-control'
            }),
            'waste_generation': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg per week',
                'step': '0.1',
                'min': '0'
            }),
        }
        labels = {
            'region': 'Your Region Type',
            'transport_km': 'Weekly Travel Distance (km)',
            'transport_type': 'Primary Transport Method',
            'electricity_units': 'Monthly Electricity (kWh)',
            'house_type': 'House/Building Type',
            'food_habit': 'Diet Type',
            'water_usage': 'Water Usage Pattern',
            'waste_generation': 'Weekly Waste (kg)',
        }
    
    def clean(self):
        cleaned_data = super().clean()
        
        # Validate transport distance
        transport_km = cleaned_data.get('transport_km')
        if transport_km and transport_km > 500:
            self.add_error('transport_km', 'Weekly distance seems too high. Please verify.')
        
        # Validate electricity units
        electricity_units = cleaned_data.get('electricity_units')
        if electricity_units and electricity_units > 500:
            self.add_error('electricity_units', 'Monthly consumption seems too high. Please verify.')
        
        return cleaned_data


class QuickEstimateForm(forms.Form):
    """
    Form for quick estimation without detailed input.
    
    PURPOSE:
    - Allow users to get quick estimates
    - Reduce friction for new users
    """
    
    region = forms.ChoiceField(
        choices=CarbonFootprint.REGION_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        }),
        label='Select Your Region Type'
    )
