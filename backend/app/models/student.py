"""Student model"""
from datetime import datetime
from .user import db

class Student(db.Model):
    """Student profile model"""
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    roll_no = db.Column(db.String(50), unique=True, nullable=False, index=True)
    branch = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.Integer, nullable=False)
    batch = db.Column(db.String(50), nullable=False, index=True)
    date_of_birth = db.Column(db.Date)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    guardian_name = db.Column(db.String(255))
    guardian_phone = db.Column(db.String(20))
    photo_url = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    attendance_records = db.relationship('Attendance', backref='student', cascade='all, delete-orphan')
    marks_records = db.relationship('Marks', backref='student', cascade='all, delete-orphan')
    fees_records = db.relationship('Fees', backref='student', cascade='all, delete-orphan')
    parent_relations = db.relationship('Parent', backref='student', cascade='all, delete-orphan')
    
    def to_dict(self, include_user=True):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'roll_no': self.roll_no,
            'branch': self.branch,
            'semester': self.semester,
            'batch': self.batch,
            'phone': self.phone,
            'guardian_name': self.guardian_name,
            'guardian_phone': self.guardian_phone,
            'created_at': self.created_at.isoformat(),
        }
        if include_user and self.user:
            data['user'] = self.user.to_dict()
        return data
