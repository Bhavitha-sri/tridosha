from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from .models import MealPlan, MealSlot
from .utils import generate_weekly_plan

@login_required
def meal_plan_dashboard(request):
    """Display current week's meal plan"""
    today = timezone.localdate()
    
    # Find active plan for today
    current_plan = MealPlan.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gte=today
    ).first()
    
    # Structure data for template: { Date: { 'date': date, 'day_name': str, 'slots': { 'breakfast': Slot... } } }
    formatted_plan_days = []
    
    if current_plan:
        # Pre-fetch slots to avoid N+1
        slots = current_plan.meal_slots.all().select_related('recipe')
        slots_by_date = {}
        for slot in slots:
            if slot.date not in slots_by_date:
                slots_by_date[slot.date] = {}
            slots_by_date[slot.date][slot.meal_type] = slot

        # Build list for 7 days
        for i in range(7):
            day_date = current_plan.start_date + timedelta(days=i)
            day_data = {
                'date': day_date,
                'day_name': day_date.strftime('%A'),
                'is_today': day_date == today,
                'slots': slots_by_date.get(day_date, {})
            }
            formatted_plan_days.append(day_data)
            
    # Get user's routine for wake up/sleep times
    from seasonal_guidance.models import DailyRoutine
    from dosha_assessment.models import Assessment
    latest_assessment = Assessment.objects.filter(user=request.user, is_completed=True).order_by('-completed_at').first()
    user_routine = None
    if latest_assessment:
        user_routine = DailyRoutine.objects.filter(dosha=latest_assessment.primary_dosha).first()
    if not user_routine:
        user_routine = DailyRoutine.objects.filter(dosha='general').first() or DailyRoutine.objects.first()

    context = {
        'current_plan': current_plan,
        'plan_days': formatted_plan_days,
        'today': today,
        'user_routine': user_routine
    }
    return render(request, 'meal_plans/dashboard.html', context)

@login_required
def print_plan(request, plan_id):
    """Print-friendly view of a meal plan"""
    plan = get_object_or_404(MealPlan, id=plan_id, user=request.user)
    
    formatted_plan_days = []
    slots = plan.meal_slots.all().select_related('recipe')
    slots_by_date = {}
    for slot in slots:
        if slot.date not in slots_by_date:
            slots_by_date[slot.date] = {}
        slots_by_date[slot.date][slot.meal_type] = slot

    for i in range(7):
        day_date = plan.start_date + timedelta(days=i)
        day_data = {
            'date': day_date,
            'day_name': day_date.strftime('%A'),
            'slots': slots_by_date.get(day_date, {})
        }
        formatted_plan_days.append(day_data)
        
    return render(request, 'meal_plans/plan_print.html', {
        'current_plan': plan,
        'plan_days': formatted_plan_days
    })

@login_required
def create_plan(request):
    """Generate a new meal plan starting today"""
    if request.method == 'POST':
        start_date = timezone.localdate()
        # Deactivate old overlapping plans if necessary, or just create new
        generate_weekly_plan(request.user, start_date)
        return redirect('meal_plans:dashboard')
    return redirect('meal_plans:dashboard')
