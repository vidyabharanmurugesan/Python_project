import eel
from datetime import date, datetime

try:
    from dateutil.relativedelta import relativedelta
except Exception:
    relativedelta = None

eel.init('web')


@eel.expose
def calculate_age(dob_str: str):
    """Return age as dict {'years','months','days'} or {'error': msg}."""
    try:
        dob = datetime.strptime(dob_str, '%Y-%m-%d').date()
    except Exception:
        return {'error': 'Invalid date format. Use YYYY-MM-DD.'}
    today = date.today()
    if dob > today:
        return {'error': 'Date of birth is in the future.'}
    if relativedelta:
        rd = relativedelta(today, dob)
        return {'years': rd.years, 'months': rd.months, 'days': rd.days}

    # Fallback: calculate using stdlib only
    years = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    months = today.month - dob.month
    days = today.day - dob.day
    if days < 0:
        import calendar
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month != 1 else today.year - 1
        days_in_prev = calendar.monthrange(prev_year, prev_month)[1]
        days += days_in_prev
        months -= 1
    if months < 0:
        months += 12
    return {'years': years, 'months': months, 'days': days}


if __name__ == '__main__':
    eel.start('index.html', size=(420, 340))
