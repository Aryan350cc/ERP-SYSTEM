"""Utility helpers"""
from datetime import datetime, timedelta
import random
import string

def generate_otp(length=6):
    """Generate OTP"""
    return ''.join(random.choices(string.digits, k=length))

def generate_receipt_no():
    """Generate unique receipt number"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f'REC-{timestamp}-{random_part}'

def calculate_cgpa(marks_list):
    """Calculate CGPA from marks list"""
    if not marks_list:
        return 0.0
    
    grade_points = {
        'A+': 4.0, 'A': 4.0, 'A-': 3.7,
        'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7,
        'D': 1.0, 'F': 0.0
    }
    
    total_points = sum(grade_points.get(m.get('grade', 'F'), 0) for m in marks_list)
    return total_points / len(marks_list) if marks_list else 0.0

def get_attendance_percentage(attended, total):
    """Calculate attendance percentage"""
    return (attended / total * 100) if total > 0 else 0

def is_due_for_payment(due_date):
    """Check if fee is due for payment"""
    return datetime.now().date() >= due_date

def paginate(query, page=1, per_page=10):
    """Paginate query results"""
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        'items': [item.to_dict() if hasattr(item, 'to_dict') else item for item in paginated.items],
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page,
    }
