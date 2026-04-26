"""Department model"""
from datetime import datetime
from .user import db

class Department(db.Model):
    """Department model"""
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), unique=True, nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False, index=True)
    hod_id = db.Column(db.Integer, db.ForeignKey('faculty.id'))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    courses = db.relationship('Course', backref='department', cascade='all, delete-orphan')
    hod = db.relationship('Faculty', foreign_keys=[hod_id], primaryjoin="Department.hod_id==Faculty.id")
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'code': self.code,
            'hod_id': self.hod_id,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
        }
