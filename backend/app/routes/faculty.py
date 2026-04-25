"""Faculty module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.models.user import db, User, RoleEnum
from app.models.faculty import Faculty
from app.models.department import Department
from app.utils.decorators import response_format, role_required, handle_errors
from app.utils.helpers import paginate

faculty_bp = Blueprint('faculty', __name__, url_prefix='/api/faculty')

@faculty_bp.route('/', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def get_faculty():
    """Get all faculty (paginated)"""
    page = request.args.get('page', 1, type=int)
    department_id = request.args.get('department_id', type=int)
    
    query = Faculty.query
    if department_id:
        query = query.filter_by(department_id=department_id)
    
    result = paginate(query.order_by(Faculty.employee_id), page)
    return response_format(data=result)

@faculty_bp.route('/<int:faculty_id>', methods=['GET'])
@jwt_required()
@handle_errors
def get_faculty_member(faculty_id):
    """Get faculty details"""
    faculty = Faculty.query.get_or_404(faculty_id, 'Faculty not found')
    return response_format(data=faculty.to_dict())

@faculty_bp.route('/', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_faculty():
    """Create new faculty"""
    data = request.get_json()
    
    user = User(
        name=data['name'],
        email=data['email'],
        role=RoleEnum.FACULTY
    )
    user.set_password(data.get('password', 'default@123'))
    db.session.add(user)
    db.session.flush()
    
    faculty = Faculty(
        user_id=user.id,
        employee_id=data['employee_id'],
        department_id=data['department_id'],
        designation=data['designation'],
        joining_date=data['joining_date'],
        phone=data.get('phone'),
        specialization=data.get('specialization'),
    )
    db.session.add(faculty)
    db.session.commit()
    
    return response_format(data=faculty.to_dict(), message='Faculty created', status_code=201)

@faculty_bp.route('/<int:faculty_id>', methods=['PUT'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def update_faculty(faculty_id):
    """Update faculty profile"""
    faculty = Faculty.query.get_or_404(faculty_id)
    data = request.get_json()
    
    for key in ['phone', 'specialization', 'qualifications', 'office_location']:
        if key in data:
            setattr(faculty, key, data[key])
    
    db.session.commit()
    return response_format(data=faculty.to_dict(), message='Faculty updated')

@faculty_bp.route('/<int:faculty_id>/subjects', methods=['GET'])
@jwt_required()
@handle_errors
def get_faculty_subjects(faculty_id):
    """Get subjects assigned to faculty"""
    faculty = Faculty.query.get_or_404(faculty_id)
    
    subjects = [s.to_dict() for s in faculty.subjects]
    return response_format(data=subjects)

@faculty_bp.route('/<int:faculty_id>', methods=['DELETE'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def delete_faculty(faculty_id):
    """Delete faculty"""
    faculty = Faculty.query.get_or_404(faculty_id)
    user = faculty.user
    
    db.session.delete(faculty)
    db.session.delete(user)
    db.session.commit()
    
    return response_format(message='Faculty deleted')
