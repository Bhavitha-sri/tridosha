from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserProfile, DietaryPreference
from .forms import UserProfileForm, DietaryPreferenceForm

from accounts.forms import UserEmailForm

@login_required
def profile_setup(request):
    """Initial profile setup view"""
    # Get or create profile/preferences
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = None
        
    try:
        diet_pref = DietaryPreference.objects.get(user=request.user)
    except DietaryPreference.DoesNotExist:
        diet_pref = None
    
    if request.method == 'POST':
        user_form = UserEmailForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        diet_form = DietaryPreferenceForm(request.POST, instance=diet_pref)
        
        if user_form.is_valid() and profile_form.is_valid() and diet_form.is_valid():
            user_form.save()
            
            profile = profile_form.save(commit=False)
            profile.user = request.user
            profile.save()
            
            diet_pref = diet_form.save(commit=False)
            diet_pref.user = request.user
            diet_pref.save()
            
            # Update profile completion status
            profile.calculate_completion()
            
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:dashboard')
    else:
        user_form = UserEmailForm(instance=request.user)
        profile_form = UserProfileForm(instance=profile)
        diet_form = DietaryPreferenceForm(instance=diet_pref)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'diet_form': diet_form,
        'is_setup': True
    }
    
    return render(request, 'user_profiles/profile_form.html', context)

@login_required
def profile_view(request):
    """View user profile details"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        return redirect('user_profiles:setup')
        
    context = {
        'profile': profile,
        'diet_pref': getattr(request.user, 'dietary_preferences', None),
        'health_goals': request.user.health_goals.all(),
        'medical_flags': request.user.medical_flags.all(),
    }
    return render(request, 'user_profiles/profile_detail.html', context)
@login_required
def test_reminder(request):
    """Manually trigger a meal reminder email for the current user"""
    from meal_plans.management.commands.send_meal_reminders import Command
    from io import StringIO
    
    out = StringIO()
    command = Command(stdout=out)
    
    # We want to force it for the current user
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        messages.warning(request, "Please create your profile first.")
        return redirect('user_profiles:setup')

    if not profile.meal_reminders_enabled:
        messages.warning(request, "Please enable meal reminders in your profile settings first.")
        return redirect('user_profiles:detail')
        
    # Run the command logic
    # The command normally runs for everyone, but we can call a method if we refactor it
    # For now, let's just use the call_command wrapper with a custom handle if possible
    # Or just simulate it here.
    
    # Let's check the command's implementation first to see if we can trigger it easily.
    # Actually, let's just simulate the email send here for testing the template/flow.
    
    from django.core.mail import send_mail
    from django.template.loader import render_to_string
    from meal_plans.models import MealPlan
    from django.utils import timezone
    
    plan = MealPlan.objects.filter(user=request.user, start_date__lte=timezone.localdate(), end_date__gte=timezone.localdate()).first()
    
    if not plan:
        messages.warning(request, "You need an active meal plan for today to receive reminders.")
        return redirect('user_profiles:detail')
        
    # Get next meal
    hour = timezone.localtime(timezone.now()).hour
    meal_type = 'breakfast'
    if 10 <= hour < 15: meal_type = 'lunch'
    elif 15 <= hour < 20: meal_type = 'dinner'
    
    slot = plan.meal_slots.filter(meal_type=meal_type, date=timezone.localdate()).first()
    
    from django.conf import settings
    context = {
        'user': request.user,
        'meal_type': meal_type,
        'recipe': slot.recipe if slot else None,
        'scheduled_time': timezone.localtime(timezone.now()), # Use a datetime object for the filter
        'site_url': request.build_absolute_uri('/')[:-1],
    }
    
    html_message = render_to_string('emails/meal_reminder.html', context)
    
    send_mail(
        subject=f'Wellness Reminder: Time for your {meal_type.title()}!',
        message=f'Hi {request.user.username}, it is time for your {meal_type} according to your Ayurvedic plan.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[request.user.email],
        html_message=html_message,
        fail_silently=False,
    )
    
    messages.success(request, "Test reminder email sent! Check the console output (in development) or your inbox.")
    return redirect('user_profiles:detail')
