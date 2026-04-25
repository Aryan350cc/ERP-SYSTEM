"""Notice model"""
from datetime import datetime
from enum import Enum
from .user import db

class NoticeVisibility(str, Enum):
    ALL = 'ALL'
    STUDENTS = 'STUDENTS'
    FACULTY = 'FACULTY'
    ADMIN = 'ADMIN'

class Notice(db.Model):
    """Notice model"""
    __tablename__ = 'notices'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    posted_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    visibility = db.Column(db.Enum(NoticeVisibility), default=NoticeVisibility.ALL)
    is_urgent = db.Column(db.Boolean, default=False)
    attachments = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self, include_author=False):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'visibility': self.visibility.value,
            'is_urgent': self.is_urgent,
            'attachments': self.attachments or [],
            'created_at': self.created_at.isoformat(),
        }
        if include_author and self.posted_by_user:
            data['author'] = {
                'id': self.posted_by_user.id,
                'name': self.posted_by_user.name,
                'email': self.posted_by_user.email,
            }
        return data
