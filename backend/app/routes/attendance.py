"""Attendance module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from datetime import datetime, date
from sqlalchemy import func
from app.models.user import db
from app.models.attendance import Attendance, AttendanceStatus
from app.models.student import Student
from app.models.subject import Subject
from app.utils.decorators import response_format, role_required, handle_errors

attendance_bp = Blueprint('attendance', __name__, url_prefix='/api/attendance')

@attendance_bp.route('/mark', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def mark_attendance():
    """Mark attendance for students"""
    data = request.get_json()
    
    subject = Subject.query.get_or_404(data['subject_id'])
    attendance_date = datetime.fromisoformat(data['date']).date()
    
    marked = []
    for student_id, status in data['attendance'].items():
        attendance = Attendance.query.filter_by(
            student_id=int(student_id),
            subject_id=data['subject_id'],
            date=attendance_date
        ).first()
        
        if attendance:
            attendance.status = AttendanceStatus(status)
        else:
            attendance = Attendance(
                student_id=int(student_id),
                subject_id=data['subject_id'],
                date=attendance_date,
                status=AttendanceStatus(status)
            )
            db.session.add(attendance)
        
        marked.append(attendance.to_dict())
    
    db.session.commit()
    return response_format(data=marked, message='Attendance marked', status_code=201)

@attendance_bp.route('/report', methods=['GET'])
@jwt_required()
@handle_errors
def attendance_report():
    """Get attendance report"""
    student_id = request.args.get('student_id', type=int)
    subject_id = request.args.get('subject_id', type=int)
    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')
    
    query = Attendance.query
    
    if student_id:
        query = query.filter_by(student_id=student_id)
    if subject_id:
        query = query.filter_by(subject_id=subject_id)
    
    if from_date:
        query = query.filter(Attendance.date >= datetime.fromisoformat(from_date).date())
    if to_date:
        query = query.filter(Attendance.date <= datetime.fromisoformat(to_date).date())
    
    records = query.all()
    
    # Calculate statistics
    total = len(records)
    present = sum(1 for r in records if r.status == AttendanceStatus.PRESENT)
    absent = sum(1 for r in records if r.status == AttendanceStatus.ABSENT)
    leave = sum(1 for r in records if r.status == AttendanceStatus.LEAVE)
    
    percentage = (present / total * 100) if total > 0 else 0
    
    return response_format(data={
        'records': [r.to_dict() for r in records],
        'statistics': {
            'total': total,
            'present': present,
            'absent': absent,
            'leave': leave,
            'percentage': round(percentage, 2),
        }
    })

@attendance_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
@handle_errors
def student_attendance(student_id):
    """Get student attendance by subject"""
    subject_id = request.args.get('subject_id', type=int)
    
    query = Attendance.query.filter_by(student_id=student_id)
    if subject_id:
        query = query.filter_by(subject_id=subject_id)
    
    records = query.all()
    
    # Group by subject and calculate percentage
    by_subject = {}
    for record in records:
        subj_id = record.subject_id
        if subj_id not in by_subject:
            by_subject[subj_id] = {'present': 0, 'absent': 0, 'leave': 0, 'subject': None}
        
        if record.status == AttendanceStatus.PRESENT:
            by_subject[subj_id]['present'] += 1
        elif record.status == AttendanceStatus.ABSENT:
            by_subject[subj_id]['absent'] += 1
        else:
            by_subject[subj_id]['leave'] += 1
        
        by_subject[subj_id]['subject'] = record.subject.to_dict()
    
    # Calculate percentages
    for subj_data in by_subject.values():
        total = subj_data['present'] + subj_data['absent'] + subj_data['leave']
        subj_data['percentage'] = (subj_data['present'] / total * 100) if total > 0 else 0
    
    return response_format(data=by_subject)
