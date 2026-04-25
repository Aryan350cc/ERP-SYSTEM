"""Timetable module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.models.user import db
from app.models.timetable import Timetable, DayOfWeek
from app.models.student import Student
from app.models.subject import Subject
from app.utils.decorators import response_format, role_required, handle_errors

timetable_bp = Blueprint('timetable', __name__, url_prefix='/api/timetable')

@timetable_bp.route('/', methods=['GET'])
@jwt_required()
@handle_errors
def get_timetable():
    """Get timetable (filtered by user role)"""
    claims = get_jwt()
    user_id = get_jwt_identity()
    
    if claims['role'] == 'STUDENT':
        # Get student's timetable
        student = Student.query.filter_by(user_id=user_id).first_or_404()
        timetable = Timetable.query.filter_by(batch=student.batch).all()
    elif claims['role'] == 'FACULTY':
        # Get faculty's timetable
        query = Timetable.query.join(Subject).join(
            db.models.Faculty, Subject.faculty_id == db.models.Faculty.id
        ).filter(db.models.Faculty.user_id == user_id)
        timetable = query.all()
    else:
        # Admin can see all
        batch = request.args.get('batch')
        if batch:
            timetable = Timetable.query.filter_by(batch=batch).all()
        else:
            timetable = Timetable.query.all()
    
    # Group by day
    by_day = {}
    for slot in timetable:
        day = slot.day_of_week.value
        if day not in by_day:
            by_day[day] = []
        by_day[day].append(slot.to_dict())
    
    return response_format(data=by_day)

@timetable_bp.route('/', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_timetable():
    """Create timetable slot"""
    data = request.get_json()
    
    slot = Timetable(
        subject_id=data['subject_id'],
        batch=data['batch'],
        day_of_week=DayOfWeek(data['day_of_week']),
        start_time=data['start_time'],
        end_time=data['end_time'],
        room_no=data.get('room_no'),
        academic_year=data.get('academic_year', '2025-26'),
    )
    db.session.add(slot)
    db.session.commit()
    
    return response_format(data=slot.to_dict(), message='Timetable slot created', status_code=201)

@timetable_bp.route('/batch/<batch>', methods=['GET'])
@jwt_required()
@handle_errors
def get_batch_timetable(batch):
    """Get timetable for a batch"""
    timetable = Timetable.query.filter_by(batch=batch).all()
    
    # Group by day
    by_day = {}
    for slot in timetable:
        day = slot.day_of_week.value
        if day not in by_day:
            by_day[day] = []
        by_day[day].append(slot.to_dict())
    
    return response_format(data=by_day)

@timetable_bp.route('/<int:slot_id>', methods=['PUT'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def update_timetable_slot(slot_id):
    """Update timetable slot"""
    slot = Timetable.query.get_or_404(slot_id)
    data = request.get_json()
    
    for key in ['start_time', 'end_time', 'room_no']:
        if key in data:
            setattr(slot, key, data[key])
    
    db.session.commit()
    return response_format(data=slot.to_dict(), message='Timetable updated')

@timetable_bp.route('/<int:slot_id>', methods=['DELETE'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def delete_timetable_slot(slot_id):
    """Delete timetable slot"""
    slot = Timetable.query.get_or_404(slot_id)
    db.session.delete(slot)
    db.session.commit()
    
    return response_format(message='Timetable slot deleted')

@timetable_bp.route('/conflicts/check', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def check_conflicts():
    """Check for timetable conflicts"""
    data = request.get_json()
    
    # Check room conflict
    room_conflict = Timetable.query.filter(
        Timetable.room_no == data['room_no'],
        Timetable.day_of_week == DayOfWeek(data['day_of_week']),
        Timetable.start_time < data['end_time'],
        Timetable.end_time > data['start_time'],
    ).count()
    
    # Check faculty conflict
    subject = Subject.query.get(data['subject_id'])
    faculty_conflict = Timetable.query.join(Subject).filter(
        Subject.faculty_id == subject.faculty_id,
        Timetable.day_of_week == DayOfWeek(data['day_of_week']),
        Timetable.start_time < data['end_time'],
        Timetable.end_time > data['start_time'],
    ).count()
    
    has_conflict = room_conflict > 0 or faculty_conflict > 0
    
    return response_format(data={
        'has_conflict': has_conflict,
        'room_conflict': room_conflict > 0,
        'faculty_conflict': faculty_conflict > 0,
    })
