"""Timetable model"""
from datetime import datetime
from enum import Enum
from .user import db

class DayOfWeek(str, Enum):
    MONDAY = 'MONDAY'
    TUESDAY = 'TUESDAY'
    WEDNESDAY = 'WEDNESDAY'
    THURSDAY = 'THURSDAY'
    FRIDAY = 'FRIDAY'
    SATURDAY = 'SATURDAY'
    SUNDAY = 'SUNDAY'

class Timetable(db.Model):
    """Timetable model"""
    __tablename__ = 'timetables'
    
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    batch = db.Column(db.String(50), nullable=False, index=True)
    day_of_week = db.Column(db.Enum(DayOfWeek), nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    room_no = db.Column(db.String(50))
    academic_year = db.Column(db.String(50), default='2025-26')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'subject': self.subject.to_dict() if self.subject else None,
            'batch': self.batch,
            'day_of_week': self.day_of_week.value,
            'start_time': self.start_time.isoformat(),
            'end_time': self.end_time.isoformat(),
            'room_no': self.room_no,
            'academic_year': self.academic_year,
        }
