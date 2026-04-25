"""Admin module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from app.models.user import db
from app.models.student import Student
from app.models.faculty import Faculty
from app.models.department import Department
from app.models.course import Course
from app.models.subject import Subject
from app.models.attendance import Attendance
from app.models.marks import Marks
from app.models.fees import Fees
from app.utils.decorators import response_format, role_required, handle_errors
from sqlalchemy import func, and_
from datetime import datetime, timedelta

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@admin_bp.route('/dashboard', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def dashboard_stats():
    """Get admin dashboard statistics"""
    total_students = Student.query.count()
    total_faculty = Faculty.query.count()
    total_departments = Department.query.count()
    total_courses = Course.query.count()
    
    # Fee stats
    unpaid_fees = db.session.query(func.sum(Fees.amount)).filter_by(
        status='UNPAID'
    ).scalar() or 0
    
    # Attendance stats for last 7 days
    week_ago = datetime.now().date() - timedelta(days=7)
    attendance_data = db.session.query(
        func.count(Attendance.id).label('count'),
        Attendance.status
    ).filter(Attendance.date >= week_ago).group_by(Attendance.status).all()
    
    return response_format(data={
        'total_students': total_students,
        'total_faculty': total_faculty,
        'total_departments': total_departments,
        'total_courses': total_courses,
        'unpaid_fees': float(unpaid_fees),
        'attendance_summary': {item[1].value: item[0] for item in attendance_data},
    })

@admin_bp.route('/departments', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def get_departments():
    """Get all departments"""
    departments = Department.query.all()
    return response_format(data=[d.to_dict() for d in departments])

@admin_bp.route('/departments', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_department():
    """Create department"""
    data = request.get_json()
    
    dept = Department(
        name=data['name'],
        code=data['code'],
        description=data.get('description'),
        hod_id=data.get('hod_id'),
    )
    db.session.add(dept)
    db.session.commit()
    
    return response_format(data=dept.to_dict(), message='Department created', status_code=201)

@admin_bp.route('/courses', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def get_courses():
    """Get all courses"""
    department_id = request.args.get('department_id', type=int)
    
    query = Course.query
    if department_id:
        query = query.filter_by(department_id=department_id)
    
    courses = query.all()
    return response_format(data=[c.to_dict() for c in courses])

@admin_bp.route('/courses', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_course():
    """Create course"""
    data = request.get_json()
    
    course = Course(
        name=data['name'],
        code=data['code'],
        department_id=data['department_id'],
        total_semesters=data.get('total_semesters', 8),
        credits=data['credits'],
        description=data.get('description'),
    )
    db.session.add(course)
    db.session.commit()
    
    return response_format(data=course.to_dict(), message='Course created', status_code=201)

@admin_bp.route('/fee-report', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def fee_report():
    """Get fee collection report"""
    month = request.args.get('month', type=int, default=datetime.now().month)
    year = request.args.get('year', type=int, default=datetime.now().year)
    
    fees = Fees.query.filter(
        func.extract('month', Fees.paid_date) == month,
        func.extract('year', Fees.paid_date) == year,
    ).all()
    
    total_collected = sum(f.amount_paid for f in fees)
    total_due = sum(f.amount - f.amount_paid for f in fees)
    
    return response_format(data={
        'month': month,
        'year': year,
        'total_collected': total_collected,
        'total_due': total_due,
        'count': len(fees),
        'details': [f.to_dict() for f in fees],
    })
