from datetime import datetime, timedelta

def calculate_days_info(dob_str):
    """
    Calculates the days old, days on earth, and milestone birthdays from a given date of birth.
    
    Args:
        dob_str (str): Date of birth as a string in 'dd/mm/yyyy' format.
        
    Returns:
        dict: A dictionary containing calculation results ('days_old', 'days_on_earth', 
              'milestone_dates', 'date_now', 'error').
    """
    try:
        # Parse the input date string
        dob = datetime.strptime(dob_str, "%d/%m/%Y").date()
    except ValueError:
        return {"error": "Invalid date format. Please use dd/mm/yyyy."}
        
    today = datetime.now().date()
    
    # Total days lived from date of birth to today
    days_old = (today - dob).days
    
    if days_old < 0:
        return {"error": "Date of birth cannot be in the future."}
        
    # Days on earth is days lived + 1 (counting the day of birth as day 1)
    days_on_earth = days_old + 1
    
    # Calculate milestones
    milestones = [7777, 10000, 15000, 20000, 25000, 30000]
    milestone_dates = {}
    
    for ms in milestones:
        # The milestone date is the date of birth + number of days
        milestone_date = dob + timedelta(days=ms)
        # Format the date properly without zero-padded days
        # e.g., 'Thu, September 24, 1992'
        formatted_date = f"{milestone_date.strftime('%a, %B')} {milestone_date.day}, {milestone_date.year}"
        milestone_dates[ms] = formatted_date
        
    # Format today's date
    now_str = f"{today.strftime('%a, %B')} {today.day}, {today.year}"
    
    return {
        "days_old": days_old,
        "days_on_earth": days_on_earth,
        "milestone_dates": milestone_dates,
        "date_now": now_str,
        "error": None
    }
