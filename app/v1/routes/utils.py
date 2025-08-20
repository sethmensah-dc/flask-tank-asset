from datetime import datetime, timedelta
from sqlalchemy import func
from models import db

def calculate_growth_metrics(model, time_period='month'):
    today = datetime.utcnow()

    # Get date ranges based on time period
    if time_period == 'week':
        current_start = today - timedelta(days=today.weekday(), weeks=0)
        current_end = today
        previous_start = today - timedelta(days=today.weekday(), weeks=1)
        previous_end = current_start - timedelta(seconds=1)
    elif time_period == 'month':
        current_month = today.month
        current_year = today.year
        previous_month = current_month - 1 if current_month > 1 else 12
        previous_year = current_year if current_month > 1 else current_year - 1

        # Current month range
        current_start = datetime(current_year, current_month, 1)
        next_month = current_month + 1 if current_month < 12 else 1
        next_year = current_year if current_month < 12 else current_year + 1
        current_end = datetime(next_year, next_month, 1) - timedelta(seconds=1)

        # Previous month range
        previous_start = datetime(previous_year, previous_month, 1)
        previous_end = current_start - timedelta(seconds=1)
    else:  # year
        current_year = today.year
        previous_year = current_year - 1

        current_start = datetime(current_year, 1, 1)
        current_end = datetime(current_year + 1, 1, 1) - timedelta(seconds=1)

        previous_start = datetime(previous_year, 1, 1)
        previous_end = datetime(current_year, 1, 1) - timedelta(seconds=1)

    # Count items created in current period
    current_count = db.session.query(func.count(model.Created_At)).filter(
        model.Created_At >= current_start,
        model.Created_At <= current_end
    ).scalar()

    # Count items created in previous period
    previous_count = db.session.query(func.count(model.Created_At)).filter(
        model.Created_At >= previous_start,
        model.Created_At <= previous_end
    ).scalar()

    # Calculate growth percentage
    growth_percentage = 0
    if previous_count > 0:
        growth_percentage = (
            (current_count - previous_count) / previous_count) * 100

    # Get total count
    total_count = db.session.query(func.count(model.Created_At)).scalar()

    # Calculate percentage of total
    percent_of_total = 0
    if total_count > 0:
        percent_of_total = (current_count / total_count) * 100

    return {
        'current_period_count': current_count,
        'previous_period_count': previous_count,
        'growth_percentage': round(growth_percentage, 2),
        'percent_of_total': round(percent_of_total, 2),
        'total_count': total_count
    }

def get_date_range(period='month'):
    today = datetime.now()
    if period == 'month':
        # Previous month
        if today.month == 1:
            start_date = datetime(today.year - 1, 12, 1)
        else:
            start_date = datetime(today.year, today.month - 1, 1)

        # Current month
        current_start = datetime(today.year, today.month, 1)
    elif period == 'quarter':
        # Get current quarter
        current_quarter = (today.month - 1) // 3 + 1

        # Previous quarter
        if current_quarter == 1:
            start_date = datetime(today.year - 1, 10, 1)  # Q4 of previous year
        else:
            start_date = datetime(today.year, (current_quarter - 1) * 3 - 2, 1)

        # Current quarter
        current_start = datetime(today.year, (current_quarter * 3) - 2, 1)
    elif period == 'year':
        # Previous year
        start_date = datetime(today.year - 1, 1, 1)
        # Current year
        current_start = datetime(today.year, 1, 1)
    else:  # custom days
        try:
            days = int(period)
            start_date = today - timedelta(days=days*2)
            current_start = today - timedelta(days=days)
        except:
            # Default to month if invalid
            if today.month == 1:
                start_date = datetime(today.year - 1, 12, 1)
            else:
                start_date = datetime(today.year, today.month - 1, 1)
            current_start = datetime(today.year, today.month, 1)

    end_date = current_start - timedelta(seconds=1)
    return start_date, end_date, current_start, today
