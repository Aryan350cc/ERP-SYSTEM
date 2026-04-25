"""Marks module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from app.models.user import db
from app.models.marks import Marks, ExamType
from app.models.student import Student
from app.models.subject import Subject
from app.utils.decorators import response_format, role_required, handle_errors
from sqlalchemy import func

marks_bp = Blueprint('marks', __name__, url_prefix='/api/marks')

@marks_bp.route('/upload', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def upload_marks():
    """Upload marks for students"""
    data = request.get_json()
    
    subject = Subject.query.get_or_404(data['subject_id'])
    exam_type = ExamType(data['exam_type'])
    semester = data['semester']
    
    uploaded = []
    for student_id, marks_data in data['marks'].items():
        marks = Marks.query.filter_by(
            student_id=int(student_id),
            subject_id=data['subject_id'],
            exam_type=exam_type,
            semester=semester
        ).first()
        
        marks_obtained = marks_data.get('marks_obtained', 0)
        max_marks = marks_data.get('max_marks', 100)
        
        # Calculate grade
        percentage = (marks_obtained / max_marks * 100) if max_marks else 0
        grade = _calculate_grade(percentage)
        
        if marks:
            marks.marks_obtained = marks_obtained
            marks.max_marks = max_marks
            marks.grade = grade
        else:
            marks = Marks(
                student_id=int(student_id),
                subject_id=data['subject_id'],
                exam_type=exam_type,
                marks_obtained=marks_obtained,
                max_marks=max_marks,
                semester=semester,
                grade=grade
            )
            db.session.add(marks)
        
        uploaded.append(marks.to_dict())
    
    db.session.commit()
    return response_format(data=uploaded, message='Marks uploaded', status_code=201)

@marks_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_marks(student_id):
    """Get marks for a student"""
    semester = request.args.get('semester', type=int)
    exam_type = request.args.get('exam_type')
    
    query = Marks.query.filter_by(student_id=student_id)
    if semester:
        query = query.filter_by(semester=semester)
    if exam_type:
        query = query.filter_by(exam_type=ExamType(exam_type))
    
    marks = query.all()
    return response_format(data=[m.to_dict() for m in marks])

@marks_bp.route('/student/<int:student_id>/cgpa', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_cgpa(student_id):
    """Calculate CGPA for student"""
    marks = Marks.query.filter_by(student_id=student_id).all()
    
    if not marks:
        return response_format(data={'cgpa': 0.0, 'gpa_by_semester': {}})
    
    # Group by semester
    by_semester = {}
    for mark in marks:
        sem = mark.semester
        if sem not in by_semester:
            by_semester[sem] = []
        by_semester[sem].append(mark)
    
    # Calculate GPA per semester
    grade_points = {
        'A+': 4.0, 'A': 4.0, 'A-': 3.7,
        'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7,
        'D': 1.0, 'F': 0.0
    }
    
    gpa_by_sem = {}
    total_points = 0
    total_subjects = 0
    
    for sem, sem_marks in sorted(by_semester.items()):
        points = sum(grade_points.get(m.grade, 0) for m in sem_marks)
        gpa = points / len(sem_marks) if sem_marks else 0
        gpa_by_sem[sem] = round(gpa, 2)
        total_points += points
        total_subjects += len(sem_marks)
    
    cgpa = total_points / total_subjects if total_subjects else 0
    
    return response_format(data={
        'cgpa': round(cgpa, 2),
        'gpa_by_semester': gpa_by_sem,
    })

@marks_bp.route('/subject/<int:subject_id>/batch/<batch>', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def get_batch_marks(subject_id, batch):
    """Get marks for entire batch in a subject"""
    marks = Marks.query.filter_by(subject_id=subject_id).join(
        Student, Marks.student_id == Student.id
    ).filter(Student.batch == batch).all()
    
    return response_format(data=[m.to_dict() for m in marks])

def _calculate_grade(percentage):
    """Calculate grade from percentage"""
    if percentage >= 90:
        return 'A+'
    elif percentage >= 85:
        return 'A'
    elif percentage >= 80:
        return 'A-'
    elif percentage >= 75:
        return 'B+'
    elif percentage >= 70:
        return 'B'
    elif percentage >= 65:
        return 'B-'
    elif percentage >= 60:
        return 'C+'
    elif percentage >= 55:
        return 'C'
    elif percentage >= 50:
        return 'C-'
    elif percentage >= 40:
        return 'D'
    else:
        return 'F'
