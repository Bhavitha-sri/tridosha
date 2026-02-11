from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from .models import SymptomLog, WeeklyCheckIn, MilestoneAchievement
from .forms import SymptomLogForm, WeeklyCheckInForm
from .utils import calculate_weekly_averages, check_milestones, generate_weekly_report

@login_required
def tracking_dashboard(request):
    """Main progress tracking dashboard"""
    today = timezone.now().date()
    
    # Check if logged today
    has_logged_today = SymptomLog.objects.filter(user=request.user, log_date=today).exists()
    
    # Recent logs
    recent_logs = SymptomLog.objects.filter(user=request.user).order_by('-log_date')[:7]
    
    # Weekly stats
    stats = calculate_weekly_averages(request.user)
    
    # 14-Day trend data for charts
    trend_days = []
    energy_data = []
    digestion_data = []
    mood_data = []
    
    end_date = today
    start_date = today - timedelta(days=13)
    
    # Get all logs for the range
    logs = SymptomLog.objects.filter(
        user=request.user, 
        log_date__range=[start_date, end_date]
    ).order_by('log_date')
    
    # Map logs to dates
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
            
    # Milestones
    milestones = MilestoneAchievement.objects.filter(user=request.user).order_by('-achieved_at')[:3]
    
    context = {
        'has_logged_today': has_logged_today,
        'recent_logs': recent_logs,
        'stats': stats,
        'milestones': milestones,
        'today': today,
        'chart_labels': trend_days,
        'energy_data': energy_data,
        'digestion_data': digestion_data,
        'mood_data': mood_data,
    }
    return render(request, 'progress_tracking/dashboard.html', context)

@login_required
def log_symptoms(request):
    """Log daily symptoms"""
    today = timezone.now().date()
    
    # Check if already logged; if so, edit existing
    try:
        instance = SymptomLog.objects.get(user=request.user, log_date=today)
    except SymptomLog.DoesNotExist:
        instance = None
        
    if request.method == 'POST':
        form = SymptomLogForm(request.POST, instance=instance)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.log_date = today
            log.save()
            
            # Post-save actions
            check_milestones(request.user)
            
            return redirect('progress_tracking:dashboard')
    else:
        form = SymptomLogForm(instance=instance)
        
    return render(request, 'progress_tracking/symptom_form.html', {'form': form, 'date': today})

@login_required
def weekly_checkin(request):
    """Weekly deep-dive check-in"""
    if request.method == 'POST':
        form = WeeklyCheckInForm(request.POST)
        if form.is_valid():
            checkin = form.save(commit=False)
            checkin.user = request.user
            # Set dates based on logic (current week)
            today = timezone.now().date()
            checkin.week_end_date = today
            checkin.week_start_date = today - timezone.timedelta(days=6)
            checkin.save()
            
            # Generate report
            generate_weekly_report(request.user)
            
            return redirect('progress_tracking:dashboard')
    else:
        form = WeeklyCheckInForm()
        
    return render(request, 'progress_tracking/checkin_form.html', {'form': form})

@login_required
def progress_history(request):
    """View historical progress reports"""
    from .models import ProgressReport
    reports = ProgressReport.objects.filter(user=request.user).order_by('-report_start_date')
    return render(request, 'progress_tracking/report_history.html', {'reports': reports})

@login_required
def report_detail(request, report_id):
    """View specific report details"""
    from .models import ProgressReport
    report = get_object_or_404(ProgressReport, id=report_id, user=request.user)
    return render(request, 'progress_tracking/report_detail.html', {'report': report})
