"""Subject model"""
from datetime import datetime
from .user import db

class Subject(db.Model):
    """Subject model"""
    __tablename__ = 'subjects'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False, index=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    credits = db.Column(db.Integer, nullable=False)
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculty.id'))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    timetable = db.relationship('Timetable', backref='subject', cascade='all, delete-orphan')
    attendance_records = db.relationship('Attendance', backref='subject', cascade='all, delete-orphan')
    marks_records = db.relationship('Marks', backref='subject', cascade='all, delete-orphan')
    
    def to_dict(self, include_faculty=False):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'name': self.name,
            'code': self.code,
            'semester': self.semester,
            'credits': self.credits,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
        }
        if include_faculty and self.faculty:
            data['faculty'] = {
                'id': self.faculty.id,
                'name': self.faculty.user.name if self.faculty.user else '',
                'employee_id': self.faculty.employee_id,
            }
        return data
