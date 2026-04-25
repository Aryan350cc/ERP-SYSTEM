"""Fees model"""
from datetime import datetime
from enum import Enum
from .user import db

class FeeStatus(str, Enum):
    PAID = 'PAID'
    UNPAID = 'UNPAID'
    PARTIAL = 'PARTIAL'

class Fees(db.Model):
    """Fees model"""
    __tablename__ = 'fees'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    due_date = db.Column(db.Date, nullable=False, index=True)
    paid_date = db.Column(db.Date)
    amount_paid = db.Column(db.Float, default=0.0)
    status = db.Column(db.Enum(FeeStatus), default=FeeStatus.UNPAID)
    receipt_no = db.Column(db.String(100), unique=True)
    fee_type = db.Column(db.String(50), nullable=False)  # Tuition, Exam, Lab, etc
    semester = db.Column(db.Integer)
    payment_method = db.Column(db.String(50))  # Online, Cash, Cheque
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        db.Index('idx_student_semester', 'student_id', 'semester'),
        db.Index('idx_status_due_date', 'status', 'due_date'),
    )
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'amount': self.amount,
            'due_date': self.due_date.isoformat(),
            'paid_date': self.paid_date.isoformat() if self.paid_date else None,
            'amount_paid': self.amount_paid,
            'status': self.status.value,
            'fee_type': self.fee_type,
            'semester': self.semester,
            'payment_method': self.payment_method,
            'created_at': self.created_at.isoformat(),
        }
