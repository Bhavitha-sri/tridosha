from django.core.management.base import BaseCommand
from django.utils import timezone
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from user_profiles.models import UserProfile
from meal_plans.models import MealPlan, MealSlot, MealReminderLog
from diet_recommendations.models import GuidelineTemplate
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Send email reminders for upcoming meals'

    def handle(self, *args, **options):
        now = timezone.now()
        today = now.date()
        current_time = now.time()
        
        self.stdout.write(f"Starting meal reminder process at {now}")
        
        # 1. Get users with reminders enabled
        profiles = UserProfile.objects.filter(meal_reminders_enabled=True).select_related('user')
        
        for profile in profiles:
            user = profile.user
            buffer_mins = profile.reminder_buffer_minutes
            
            # 2. Get today's meal plan
            meal_plan = MealPlan.objects.filter(
                user=user, 
                start_date__lte=today, 
                end_date__gte=today
            ).first()
            
            if not meal_plan:
                continue
                
            # 3. Get recommended times for user's dosha
            primary_dosha = profile.primary_dosha
            if not primary_dosha:
                continue
                
            guidelines = GuidelineTemplate.objects.filter(dosha=primary_dosha).first()
            if not guidelines:
                continue
                
            # Mapping meal types to guideline times
            meal_times = {
                'breakfast': guidelines.breakfast_time,
                'lunch': guidelines.lunch_time,
                'dinner': guidelines.dinner_time,
            }
            
            # 4. Check each meal slot for today
            slots = MealSlot.objects.filter(meal_plan=meal_plan, date=today).select_related('recipe')
            
            for slot in slots:
                scheduled_time = meal_times.get(slot.meal_type)
                if not scheduled_time:
                    continue
                
                # Calculate window
                scheduled_dt = datetime.combine(today, scheduled_time)
                # Ensure scheduled_dt is timezone aware
                scheduled_dt = timezone.make_aware(scheduled_dt, timezone.get_current_timezone())
                
                diff = scheduled_dt - now
                diff_mins = diff.total_seconds() / 60
                
                # If meal is coming up within the buffer window
                if 0 <= diff_mins <= buffer_mins:
                    # Check if already sent
                    if not MealReminderLog.objects.filter(user=user, meal_slot=slot).exists():
                        self.stdout.write(f"Sending reminder to {user.email} for {slot.meal_type} at {scheduled_time}")
                        
                        try:
                            # Render template
                            context = {
                                'user': user,
                                'meal_type': slot.get_meal_type_display(),
                                'recipe': slot.recipe,
                                'scheduled_time': scheduled_time,
                                'site_url': 'http://localhost:8000', # In production, use real URL
                            }
                            html_message = render_to_string('emails/meal_reminder.html', context)
                            
                            recipe_name = slot.recipe.name if slot.recipe else "your balanced meal"
                            send_mail(
                                subject=f"Tridosha Reminder: Time for {slot.get_meal_type_display()}",
                                message=f"Time to eat {recipe_name}! View details on the dashboard.",
                                from_email=settings.DEFAULT_FROM_EMAIL or 'noreply@tridosha.com',
                                recipient_list=[user.email],
                                html_message=html_message,
                                fail_silently=False,
                            )
                            
                            # Log the sent reminder
                            MealReminderLog.objects.create(user=user, meal_slot=slot)
                            self.stdout.write(self.style.SUCCESS(f"Successfully sent reminder to {user.username}"))
                            
                        except Exception as e:
                            self.stderr.write(self.style.ERROR(f"Failed to send email to {user.username}: {str(e)}"))
        
        self.stdout.write("Meal reminder process completed.")
