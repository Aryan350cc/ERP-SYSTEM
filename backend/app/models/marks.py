"""Marks model"""
from datetime import datetime
from enum import Enum
from .user import db

class ExamType(str, Enum):
    INTERNAL = 'INTERNAL'
    MIDTERM = 'MIDTERM'
    FINAL = 'FINAL'
    PRACTICAL = 'PRACTICAL'

class Marks(db.Model):
    """Marks model"""
    __tablename__ = 'marks'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    exam_type = db.Column(db.Enum(ExamType), nullable=False)
    marks_obtained = db.Column(db.Float, nullable=False)
    max_marks = db.Column(db.Float, default=100.0)
    semester = db.Column(db.Integer, nullable=False)
    grade = db.Column(db.String(2))
    remarks = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('student_id', 'subject_id', 'exam_type', 'semester', 
                           name='unique_marks'),
        db.Index('idx_student_subject_semester', 'student_id', 'subject_id', 'semester'),
    )
    
    def calculate_percentage(self):
        """Calculate percentage"""
        return (self.marks_obtained / self.max_marks * 100) if self.max_marks else 0
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'subject_id': self.subject_id,
            'exam_type': self.exam_type.value,
            'marks_obtained': self.marks_obtained,
            'max_marks': self.max_marks,
            'percentage': self.calculate_percentage(),
            'semester': self.semester,
            'grade': self.grade,
            'created_at': self.created_at.isoformat(),
        }
