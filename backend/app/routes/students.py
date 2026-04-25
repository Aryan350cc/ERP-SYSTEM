"""Students module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.models.user import db, User, RoleEnum
from app.models.student import Student
from app.models.attendance import Attendance
from app.models.marks import Marks
from app.models.fees import Fees
from app.utils.decorators import response_format, role_required, handle_errors
from app.utils.helpers import paginate

students_bp = Blueprint('students', __name__, url_prefix='/api/students')

@students_bp.route('/', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def get_students():
    """Get all students (paginated)"""
    page = request.args.get('page', 1, type=int)
    batch = request.args.get('batch')
    semester = request.args.get('semester', type=int)
    branch = request.args.get('branch')
    
    query = Student.query
    if batch:
        query = query.filter_by(batch=batch)
    if semester:
        query = query.filter_by(semester=semester)
    if branch:
        query = query.filter_by(branch=branch)
    
    result = paginate(query.order_by(Student.roll_no), page)
    return response_format(data=result)

@students_bp.route('/<int:student_id>', methods=['GET'])
@jwt_required()
@handle_errors
def get_student(student_id):
    """Get student details"""
    claims = get_jwt()
    user_id = get_jwt_identity()
    
    student = Student.query.get_or_404(student_id, 'Student not found')
    
    # Check access permissions
    if claims['role'] == 'STUDENT' and student.user_id != user_id:
        return response_format(success=False, message='Unauthorized', status_code=403)
    
    return response_format(data=student.to_dict())

@students_bp.route('/', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_student():
    """Create new student"""
    data = request.get_json()
    
    user = User(
        name=data['name'],
        email=data['email'],
        role=RoleEnum.STUDENT
    )
    user.set_password(data.get('password', 'default@123'))
    db.session.add(user)
    db.session.flush()
    
    student = Student(
        user_id=user.id,
        roll_no=data['roll_no'],
        branch=data['branch'],
        semester=data['semester'],
        batch=data['batch'],
        phone=data.get('phone'),
        guardian_name=data.get('guardian_name'),
        guardian_phone=data.get('guardian_phone'),
    )
    db.session.add(student)
    db.session.commit()
    
    return response_format(data=student.to_dict(), message='Student created', status_code=201)

@students_bp.route('/<int:student_id>', methods=['PUT'])
@jwt_required()
@role_required('SUPER_ADMIN', 'STUDENT')
@handle_errors
def update_student(student_id):
    """Update student profile"""
    student = Student.query.get_or_404(student_id)
    data = request.get_json()
    
    for key in ['phone', 'guardian_name', 'guardian_phone', 'branch', 'semester']:
        if key in data:
            setattr(student, key, data[key])
    
    db.session.commit()
    return response_format(data=student.to_dict(), message='Student updated')

@students_bp.route('/<int:student_id>/attendance', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_attendance(student_id):
    """Get student attendance"""
    subject_id = request.args.get('subject_id', type=int)
    
    query = Attendance.query.filter_by(student_id=student_id)
    if subject_id:
        query = query.filter_by(subject_id=subject_id)
    
    records = query.all()
    return response_format(data=[r.to_dict() for r in records])

@students_bp.route('/<int:student_id>/marks', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_marks(student_id):
    """Get student marks"""
    semester = request.args.get('semester', type=int)
    
    query = Marks.query.filter_by(student_id=student_id)
    if semester:
        query = query.filter_by(semester=semester)
    
    records = query.all()
    return response_format(data=[r.to_dict() for r in records])

@students_bp.route('/<int:student_id>/fees', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_fees(student_id):
    """Get student fees"""
    status = request.args.get('status')
    
    query = Fees.query.filter_by(student_id=student_id)
    if status:
        query = query.filter_by(status=status)
    
    records = query.all()
    total_due = sum(f.amount - f.amount_paid for f in query if f.status != 'PAID')
    
    return response_format(data={
        'fees': [r.to_dict() for r in records],
        'total_due': total_due,
    })
