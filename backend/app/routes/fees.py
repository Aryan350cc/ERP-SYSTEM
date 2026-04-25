"""Fees module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from datetime import datetime
from app.models.user import db
from app.models.fees import Fees, FeeStatus
from app.models.student import Student
from app.utils.decorators import response_format, role_required, handle_errors
from app.utils.helpers import generate_receipt_no

fees_bp = Blueprint('fees', __name__, url_prefix='/api/fees')

@fees_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
@handle_errors
def get_student_fees(student_id):
    """Get fees for a student"""
    claims = get_jwt()
    user_id = get_jwt_identity()
    
    # Check access
    if claims['role'] == 'STUDENT':
        student = Student.query.filter_by(user_id=user_id).first()
        if not student or student.id != student_id:
            return response_format(success=False, message='Unauthorized', status_code=403)
    
    fees = Fees.query.filter_by(student_id=student_id).all()
    
    total_amount = sum(f.amount for f in fees)
    total_paid = sum(f.amount_paid for f in fees)
    total_due = total_amount - total_paid
    
    return response_format(data={
        'fees': [f.to_dict() for f in fees],
        'summary': {
            'total_amount': total_amount,
            'total_paid': total_paid,
            'total_due': total_due,
        }
    })

@fees_bp.route('/', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def create_fee():
    """Create fee entry"""
    data = request.get_json()
    
    fee = Fees(
        student_id=data['student_id'],
        amount=data['amount'],
        due_date=datetime.fromisoformat(data['due_date']).date(),
        fee_type=data['fee_type'],
        semester=data.get('semester'),
        description=data.get('description'),
    )
    db.session.add(fee)
    db.session.commit()
    
    return response_format(data=fee.to_dict(), message='Fee created', status_code=201)

@fees_bp.route('/pay', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN', 'STUDENT')
@handle_errors
def process_payment():
    """Process fee payment"""
    data = request.get_json()
    
    fee = Fees.query.get_or_404(data['fee_id'])
    amount_paid = data['amount_paid']
    
    fee.amount_paid += amount_paid
    fee.payment_method = data.get('payment_method', 'Online')
    
    if fee.amount_paid >= fee.amount:
        fee.status = FeeStatus.PAID
        fee.paid_date = datetime.now().date()
    else:
        fee.status = FeeStatus.PARTIAL
    
    fee.receipt_no = generate_receipt_no()
    
    db.session.commit()
    
    return response_format(
        data=fee.to_dict(),
        message='Payment processed successfully'
    )

@fees_bp.route('/pending', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def get_pending_fees():
    """Get all pending fees"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    query = Fees.query.filter(
        Fees.status.in_([FeeStatus.UNPAID, FeeStatus.PARTIAL])
    ).order_by(Fees.due_date)
    
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return response_format(data={
        'fees': [f.to_dict() for f in paginated.items],
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page,
    })

@fees_bp.route('/overdue', methods=['GET'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def get_overdue_fees():
    """Get overdue fees"""
    from datetime import date
    
    fees = Fees.query.filter(
        Fees.due_date < date.today(),
        Fees.status != FeeStatus.PAID
    ).all()
    
    return response_format(data=[f.to_dict() for f in fees])
