from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
import datetime
from datetime import timedelta, datetime
from django.db.models import Q
from dosha_assessment.models import Assessment
from progress_tracking.models import SymptomLog, MilestoneAchievement
from recipes.models import Recipe
from seasonal_guidance.models import SeasonalGuidance, DailyRoutine
from seasonal_guidance.utils import get_current_season_key
from .forms import CustomUserCreationForm

def signup(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            # Link anonymous assessment if exists in session
            assessment_id = request.session.get('assessment_id')
            if assessment_id:
                try:
                    assessment = Assessment.objects.get(id=assessment_id, user=None)
                    assessment.user = user
                    assessment.save()
                except Assessment.DoesNotExist:
                    pass
            
            # Send Welcome Email
            try:
                from django.core.mail import send_mail
                from django.template.loader import render_to_string
                from django.conf import settings
                
                context = {
                    'user': user,
                    'site_url': settings.SITE_URL,
                }
                html_message = render_to_string('emails/welcome.html', context)
                
                send_mail(
                    subject='Welcome to Tridosha - Your Ayurvedic Journey Begins!',
                    message=f'Namaste {user.username}, welcome to Tridosha! Your journey to wellness begins here.',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    html_message=html_message,
                    fail_silently=True,
                )
            except Exception:
                pass # Don't block signup if email fails
                
            messages.success(request, f'Welcome {user.username}! Your account has been created.')
            return redirect('accounts:dashboard')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/signup.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                
                # Link anonymous assessment if exists in session
                assessment_id = request.session.get('assessment_id')
                if assessment_id:
                    try:
                        assessment = Assessment.objects.get(id=assessment_id, user=None)
                        assessment.user = user
                        assessment.save()
                    except Assessment.DoesNotExist:
                        pass
                
                messages.success(request, f'Welcome back, {username}!')
                next_url = request.GET.get('next', 'accounts:dashboard')
                return redirect(next_url)
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def dashboard(request):
    """User dashboard showing assessments and quick links"""
    # Get user's latest assessment
    latest_assessment = Assessment.objects.filter(
        user=request.user,
        is_completed=True
    ).order_by('-completed_at').first()
    
    # Get all assessments count
    total_assessments = Assessment.objects.filter(
        user=request.user,
        is_completed=True
    ).count()
    
    # Check if user has profile
    has_profile = hasattr(request.user, 'userprofile') and request.user.userprofile.is_complete
    
    # Get tracking stats
    
    # Total logs
    total_logs = SymptomLog.objects.filter(user=request.user).count()
    
    # Simple streak calculation (consecutive days ending today or yesterday)
    # This is a basic implementation; for robust streaks, more logic is needed
    recent_logs = SymptomLog.objects.filter(user=request.user).order_by('-log_date')[:30]
    current_streak = 0
    if recent_logs:
        # Check if last log was today or yesterday to keep streak alive
        today = timezone.localdate()
        last_log_date = recent_logs[0].log_date
        
        if last_log_date == today or last_log_date == today - timedelta(days=1):
            current_streak = 1
            check_date = last_log_date - timedelta(days=1)
            
            for log in recent_logs[1:]:
                if log.log_date == check_date:
                    current_streak += 1
                    check_date -= datetime.timedelta(days=1)
                elif log.log_date > check_date:
                    # Duplicate day, ignore
                    continue
                else:
                    # Break in streak
                    break
    
    recent_milestones = MilestoneAchievement.objects.filter(
        user=request.user
    ).order_by('-achieved_at')[:3]
    
    # 14-Day Wellness Trend Data
    today = timezone.localdate()
    trend_days = []
    energy_data = []
    digestion_data = []
    mood_data = []
    
    start_date = today - timedelta(days=13)
    
    logs = SymptomLog.objects.filter(
        user=request.user, 
        log_date__range=[start_date, today]
    ).order_by('log_date')
    
    log_map = {log.log_date: log for log in logs}
    
    for i in range(14):
        date = start_date + timedelta(days=i)
        trend_days.append(date.strftime('%b %d'))
        log = log_map.get(date)
        if log:
            energy_data.append(log.energy_level)
            digestion_data.append(log.digestion_score)
            mood_data.append(log.mood_score)
        else:
            energy_data.append(None)
            digestion_data.append(None)
            mood_data.append(None)
    
    # Get current season
    current_season_key = get_current_season_key()
    current_season = SeasonalGuidance.objects.filter(season=current_season_key).first()

    # Get Daily Routine for user's dosha
    user_routine = None
    if latest_assessment:
        user_routine = DailyRoutine.objects.filter(dosha=latest_assessment.primary_dosha).first()
    
    if not user_routine:
        user_routine = DailyRoutine.objects.filter(dosha='general').first() or DailyRoutine.objects.first()

    # Next Meal Logic - Synchronized with Daily Routine
    current_time = timezone.localtime(timezone.now()).time()
    next_meal_type = 'breakfast'
    
    # helper to convert string time like "8:00 AM" to time object
    def parse_routine_time(time_str, default_hour):
        try:
            return datetime.strptime(time_str, '%I:%M %p').time()
        except (ValueError, TypeError):
            return datetime.strptime(f"{default_hour}:00", '%H:%M').time()

    if user_routine:
        b_time = parse_routine_time(user_routine.breakfast_time, 8)
        l_time = parse_routine_time(user_routine.lunch_time, 13)
        d_time = parse_routine_time(user_routine.dinner_time, 19)
        
        if current_time < b_time:
            next_meal_type = 'breakfast'
        elif current_time < l_time:
            next_meal_type = 'lunch'
        elif current_time < d_time:
            next_meal_type = 'dinner'
        else:
            next_meal_type = 'breakfast' # Tomorrow
    else:
        # Fallback to hardcoded if no routine found
        hour = current_time.hour
        if 5 <= hour < 10: next_meal_type = 'breakfast'
        elif 10 <= hour < 15: next_meal_type = 'lunch'
        elif 15 <= hour < 20: next_meal_type = 'dinner'
        else: next_meal_type = 'breakfast'
    
    # Suggest a recipe for next meal balancing user's dosha
    suggested_recipe = None
    if latest_assessment:
        primary = latest_assessment.primary_dosha
        preferred_recipes = Recipe.objects.filter(meal_type=next_meal_type, is_active=True)
        if primary == 'vata':
            suggested_recipe = preferred_recipes.filter(vata_effect='balances').first()
        elif primary == 'pitta':
            suggested_recipe = preferred_recipes.filter(pitta_effect='balances').first()
        elif primary == 'kapha':
            suggested_recipe = preferred_recipes.filter(kapha_effect='balances').first()
    
    if not suggested_recipe:
        suggested_recipe = Recipe.objects.filter(meal_type=next_meal_type, is_active=True).first()

    # Get all assessments history
    assessments_history = Assessment.objects.filter(
        user=request.user,
        is_completed=True
    ).order_by('-completed_at')
    
    context = {
        'latest_assessment': latest_assessment,
        'total_assessments': total_assessments,
        'has_profile': has_profile,
        'total_logs': total_logs,
        'current_streak': current_streak,
        'recent_milestones': recent_milestones,
        'chart_labels': trend_days,
        'energy_data': energy_data,
        'digestion_data': digestion_data,
        'mood_data': mood_data,
        'assessments_history': assessments_history,
        'current_season': current_season,
        'user_routine': user_routine,
        'next_meal_type': next_meal_type,
        'suggested_recipe': suggested_recipe,
    }

    
    return render(request, 'accounts/dashboard.html', context)
