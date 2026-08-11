from django.utils import timezone

def get_current_season_key(date=None):
    """
    Determine the current Ayurvedic season based on month.
    (Simplified for Northern Hemisphere / India)
    """
    if date is None:
        date = timezone.localtime(timezone.now())
    
    month = date.month
    
    # Mapping months to seasons (approximate)
    if month in [3, 4]:
        return 'spring'
    elif month in [5, 6]:
        return 'summer'
    elif month in [7, 8]:
        return 'monsoon'
    elif month in [9, 10]:
        return 'autumn'
    elif month in [11, 12]:
        return 'early_winter'
    else: # 1, 2
        return 'late_winter'
