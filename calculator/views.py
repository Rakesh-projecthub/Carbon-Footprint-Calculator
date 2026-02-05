from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Avg, Sum
from .models import CarbonFootprint, EmissionEstimate
from .forms import UserRegistrationForm, CarbonFootprintForm, QuickEstimateForm
from .visualization import generate_pie_chart, generate_comparison_bar_chart, generate_trend_chart
from .utils import get_reduction_suggestions, calculate_statistics
import json

def home(request):
    """
    Home page view.
    
    PURPOSE:
    - Display landing page with SDG-13 information
    - Show "Get Started" call-to-action
    - Display general statistics
    
    CONTEXT:
    - featured_stats: Global and platform statistics
    """
    
    # Calculate platform statistics
    total_users = CarbonFootprint.objects.values('user').distinct().count()
    total_emissions = CarbonFootprint.objects.aggregate(Sum('total_emission'))['total_emission__sum'] or 0
    avg_emission = CarbonFootprint.objects.aggregate(Avg('total_emission'))['total_emission__avg'] or 0
    
    featured_stats = {
        'total_users': total_users,
        'total_emissions': round(total_emissions, 0),
        'avg_emission': round(avg_emission, 0),
    }
    
    return render(request, 'calculator/home.html', {
        'featured_stats': featured_stats,
    })


def signup(request):
    """
    User registration view.
    
    PURPOSE:
    - Handle new user registration
    - Validate form data
    - Create user account
    
    PROCESS:
    1. Display registration form
    2. Validate inputs on form submission
    3. Create user if valid
    4. Redirect to login page
    """
    
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'calculator/signup.html', {'form': form})


def login_view(request):
    """
    User login view.
    
    PURPOSE:
    - Authenticate user credentials
    - Create session
    - Redirect to dashboard
    
    PROCESS:
    1. Display login form
    2. Authenticate username and password
    3. Create session if valid
    4. Redirect to dashboard
    """
    
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'calculator/login.html')


def logout_view(request):
    """Logout user and redirect to home."""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required(login_url='login')
def dashboard(request):
    """
    User dashboard view.
    
    PURPOSE:
    - Display user's carbon calculation history
    - Show summary statistics
    - Provide navigation to calculate/visualize
    
    CONTEXT:
    - recent_calculations: Last 10 user's calculations
    - total_emission: Sum of all user's emissions
    - avg_emission: Average emission from user's calculations
    - total_reduction: Estimated CO2 reduction if user follows suggestions
    """
    
    user_calculations = request.user.carbon_footprints.all()
    
    # Calculate statistics
    total_emission = sum(calc.total_emission for calc in user_calculations) if user_calculations.exists() else 0
    avg_emission = total_emission / user_calculations.count() if user_calculations.exists() else 0
    
    context = {
        'recent_calculations': user_calculations[:10],
        'total_emission': round(total_emission, 2),
        'avg_emission': round(avg_emission, 2),
        'calculation_count': user_calculations.count(),
    }
    
    return render(request, 'calculator/dashboard.html', context)


@login_required(login_url='login')
def carbon_form(request):
    """
    Carbon calculation form view.
    
    PURPOSE:
    - Display form for carbon input
    - Handle form submission
    - Calculate emissions
    - Save to database
    
    PROCESS:
    1. Display carbon input form
    2. Validate input on submission
    3. Create CarbonFootprint object
    4. Calculate emissions using model method
    5. Save to database
    6. Redirect to results page
    
    DATA FLOW:
    User Input → Form Validation → Model Calculation → Database → Results Page
    """
    
    if request.method == 'POST':
        form = CarbonFootprintForm(request.POST)
        if form.is_valid():
            carbon_data = form.save(commit=False)
            carbon_data.user = request.user
            
            # Calculate emissions
            carbon_data.calculate_emissions()
            carbon_data.save()
            
            messages.success(request, 'Carbon footprint calculated successfully!')
            return redirect('result', pk=carbon_data.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CarbonFootprintForm()
    
    return render(request, 'calculator/form.html', {'form': form})


@login_required(login_url='login')
def result(request, pk):
    """
    Carbon calculation result view.
    
    PURPOSE:
    - Display calculated carbon footprint
    - Show category breakdown
    - Provide reduction suggestions
    - Offer visualization options
    
    CONTEXT:
    - carbon_data: CarbonFootprint object
    - suggestions: List of reduction suggestions
    - emission_level: Low/Medium/High classification
    """
    
    carbon_data = get_object_or_404(CarbonFootprint, pk=pk, user=request.user)
    suggestions = get_reduction_suggestions(carbon_data)
    
    context = {
        'carbon_data': carbon_data,
        'suggestions': suggestions,
        'emission_level': carbon_data.get_emission_level_display(),
    }
    
    return render(request, 'calculator/result.html', context)


@login_required(login_url='login')
def visualize(request, pk):
    """
    Visualization page view.
    
    PURPOSE:
    - Generate and display charts
    - Show emission insights
    - Compare with user's history
    
    PROCESS:
    1. Get carbon calculation record
    2. Generate pie chart (category breakdown)
    3. Generate bar chart (comparison)
    4. Generate trend chart (if multiple records)
    5. Pass image paths to template
    
    CONTEXT:
    - carbon_data: CarbonFootprint object
    - pie_chart: URL to pie chart image
    - bar_chart: URL to bar chart image
    - trend_chart: URL to trend chart image (if exists)
    """
    
    carbon_data = get_object_or_404(CarbonFootprint, pk=pk, user=request.user)
    
    try:
        # Generate charts
        pie_chart = generate_pie_chart(carbon_data, request.user.id)
        bar_chart = generate_comparison_bar_chart(carbon_data, request.user.id)
        trend_chart = generate_trend_chart(request.user.carbon_footprints.all())
        
        context = {
            'carbon_data': carbon_data,
            'pie_chart': f'/media/charts/{pie_chart}',
            'bar_chart': f'/media/charts/{bar_chart}',
            'trend_chart': f'/media/charts/{trend_chart}' if trend_chart else None,
        }
    except Exception as e:
        messages.error(request, f'Error generating charts: {str(e)}')
        context = {'carbon_data': carbon_data}
    
    return render(request, 'calculator/visualize.html', context)


@login_required(login_url='login')
def comparison(request):
    """
    Comparison view - Compare user's emissions with statistics.
    
    PURPOSE:
    - Show user's emissions vs platform average
    - Compare with different regions/habits
    - Provide benchmarking insights
    """
    
    user_calcs = request.user.carbon_footprints.all()
    
    if not user_calcs.exists():
        messages.warning(request, 'No calculations found. Please calculate your carbon footprint first.')
        return redirect('carbon_form')
    
    user_avg = sum(calc.total_emission for calc in user_calcs) / user_calcs.count()
    platform_avg = CarbonFootprint.objects.aggregate(Avg('total_emission'))['total_emission__avg'] or 0
    
    # Calculate by emission level
    stats = calculate_statistics()
    
    context = {
        'user_avg': round(user_avg, 2),
        'platform_avg': round(platform_avg, 2),
        'user_calcs_count': user_calcs.count(),
        'stats': stats,
    }
    
    return render(request, 'calculator/comparison.html', context)


@login_required(login_url='login')
def delete_record(request, pk):
    """Delete a carbon calculation record."""
    
    carbon_data = get_object_or_404(CarbonFootprint, pk=pk, user=request.user)
    
    if request.method == 'POST':
        carbon_data.delete()
        messages.success(request, 'Record deleted successfully!')
        return redirect('dashboard')
    
    return render(request, 'calculator/confirm_delete.html', {'carbon_data': carbon_data})


@login_required(login_url='login')
def about_sdg(request):
    """Display information about SDG-13 Climate Action."""
    
    sdg_info = {
        'title': 'SDG 13: Climate Action',
        'description': '''
        Sustainable Development Goal 13 aims to take urgent action to combat climate change 
        and its impacts. Climate change is a global challenge that affects every country on 
        every continent. It disrupts national economies and affects lives, costing people, 
        communities and countries dearly today and even more tomorrow.
        ''',
        'targets': [
            'Strengthen resilience and adaptive capacity to climate-related hazards',
            'Integrate climate change mitigation into policies and planning',
            'Improve education and awareness on climate change',
            'Implement UNFCCC commitment to limit global warming',
        ]
    }
    
    return render(request, 'calculator/about_sdg.html', {'sdg_info': sdg_info})
