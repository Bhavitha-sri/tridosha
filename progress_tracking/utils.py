from django.db.models import Avg, Count
from django.utils import timezone
from datetime import timedelta
from .models import SymptomLog, ProgressReport, MilestoneAchievement

def calculate_weekly_averages(user, end_date=None):
    """
    Calculate average scores for the past 7 days.
    """
    if end_date is None:
        end_date = timezone.localdate()
        
    start_date = end_date - timedelta(days=6)
    
    logs = SymptomLog.objects.filter(
        user=user,
        log_date__range=[start_date, end_date]
    )
    
    if not logs.exists():
        return None
        
    aggregates = logs.aggregate(
        avg_digestion=Avg('digestion_score'),
        avg_energy=Avg('energy_level'),
        avg_sleep=Avg('sleep_quality'),
        avg_mood=Avg('mood_score')
    )
    
    return aggregates

def check_milestones(user):
    """
    Check and award milestones based on user activity.
    """
    # 1. Consistent Tracking (7 days)
    recent_logs = SymptomLog.objects.filter(user=user).order_by('-log_date')[:7]
    if len(recent_logs) == 7:
        is_consecutive = True
        for i in range(6):
            if (recent_logs[i].log_date - recent_logs[i+1].log_date).days != 1:
                is_consecutive = False
                break
        
        if is_consecutive:
            _award_milestone(user, 'consistent_tracking', 'Week Streak!', 'Tracked symptoms for 7 consecutive days.')

    # 2. First Week
    total_logs = SymptomLog.objects.filter(user=user).count()
    if total_logs >= 7:
        _award_milestone(user, 'week_1', 'One Week Down', 'Completed first week of health tracking.')
        
    # 3. High Scores (Improvement)
    # Get latest log
    latest = SymptomLog.objects.filter(user=user).order_by('-log_date').first()
    if latest:
        if latest.digestion_score >= 4:
            _award_milestone(user, 'improved_digestion', 'Digestive Health', 'Achieved high digestion score.')

def _award_milestone(user, m_type, title, desc):
    """Helper to create milestone if not exists"""
    MilestoneAchievement.objects.get_or_create(
        user=user,
        milestone_type=m_type,
        defaults={'title': title, 'description': desc}
    )

def generate_weekly_report(user):
    """
    Generate or update the progress report for the current week.
    """
    end_date = timezone.localdate()
    start_date = end_date - timedelta(days=6)
    
    # Check if report already exists for this period
    report, created = ProgressReport.objects.get_or_create(
        user=user,
        report_start_date=start_date,
        report_end_date=end_date
    )
    
    stats = calculate_weekly_averages(user, end_date)
    if stats:
        report.avg_digestion_score = stats['avg_digestion']
        report.avg_energy_level = stats['avg_energy']
        report.avg_sleep_quality = stats['avg_sleep']
        report.avg_mood_score = stats['avg_mood']
        
        # Simple insight generation
        insights = []
        if (report.avg_digestion_score or 0) > 3.5:
            insights.append("Digestion has been strong this week.")
        if (report.avg_sleep_quality or 0) < 3.0:
            report.areas_for_improvement = "Sleep quality is low. Try the evening routine tips."
            
        report.positive_changes = " ".join(insights)
        report.save()
        
    return report
