"""Faculty model"""
from datetime import datetime
from .user import db

class Faculty(db.Model):
    """Faculty profile model"""
    __tablename__ = 'faculty'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    employee_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    designation = db.Column(db.String(100), nullable=False)
    joining_date = db.Column(db.Date, nullable=False)
    phone = db.Column(db.String(20))
    specialization = db.Column(db.String(255))
    qualifications = db.Column(db.Text)
    office_location = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    department = db.relationship('Department', backref='faculty_members', foreign_keys='Faculty.department_id')
    subjects = db.relationship('Subject', backref='faculty', cascade='all, delete-orphan')
    
    def to_dict(self, include_user=True):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'employee_id': self.employee_id,
            'designation': self.designation,
            'phone': self.phone,
            'specialization': self.specialization,
            'created_at': self.created_at.isoformat(),
        }
        if self.department:
            data['department'] = {
                'id': self.department.id,
                'name': self.department.name,
                'code': self.department.code,
            }
        if include_user and self.user:
            data['user'] = self.user.to_dict()
        return data
