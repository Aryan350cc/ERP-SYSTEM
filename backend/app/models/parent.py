"""Parent model"""
from datetime import datetime
from .user import db

class Parent(db.Model):
    """Parent model - links parents to students"""
    __tablename__ = 'parents'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    relation = db.Column(db.String(50), nullable=False)  # Father, Mother, Guardian
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'student_id', name='unique_parent_student'),
    )
    
    def to_dict(self, include_user=True):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'student_id': self.student_id,
            'relation': self.relation,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at.isoformat(),
        }
        if include_user and self.user:
            data['user'] = self.user.to_dict()
        return data
