"""Notices module routes"""
from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app.models.user import db, RoleEnum
from app.models.notice import Notice, NoticeVisibility
from app.utils.decorators import response_format, role_required, handle_errors

notices_bp = Blueprint('notices', __name__, url_prefix='/api/notices')

@notices_bp.route('/', methods=['GET'])
@jwt_required()
@handle_errors
def get_notices():
    """Get notices visible to user"""
    claims = get_jwt()
    user_role = claims['role']
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    # Build visibility filter
    if user_role == 'STUDENT':
        visible = [NoticeVisibility.ALL, NoticeVisibility.STUDENTS]
    elif user_role == 'FACULTY':
        visible = [NoticeVisibility.ALL, NoticeVisibility.FACULTY]
    elif user_role == 'SUPER_ADMIN':
        visible = [NoticeVisibility.ALL, NoticeVisibility.ADMIN]
    else:
        visible = [NoticeVisibility.ALL]
    
    query = Notice.query.filter(
        Notice.visibility.in_(visible)
    ).order_by(Notice.created_at.desc())
    
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return response_format(data={
        'notices': [n.to_dict(include_author=True) for n in paginated.items],
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page,
    })

@notices_bp.route('/', methods=['POST'])
@jwt_required()
@role_required('SUPER_ADMIN', 'FACULTY')
@handle_errors
def create_notice():
    """Create new notice"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    notice = Notice(
        title=data['title'],
        content=data['content'],
        posted_by=user_id,
        visibility=NoticeVisibility(data.get('visibility', 'ALL')),
        is_urgent=data.get('is_urgent', False),
        attachments=data.get('attachments', []),
    )
    db.session.add(notice)
    db.session.commit()
    
    return response_format(
        data=notice.to_dict(include_author=True),
        message='Notice created',
        status_code=201
    )

@notices_bp.route('/<int:notice_id>', methods=['GET'])
@jwt_required()
@handle_errors
def get_notice(notice_id):
    """Get notice details"""
    notice = Notice.query.get_or_404(notice_id, 'Notice not found')
    return response_format(data=notice.to_dict(include_author=True))

@notices_bp.route('/<int:notice_id>', methods=['PUT'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def update_notice(notice_id):
    """Update notice"""
    notice = Notice.query.get_or_404(notice_id)
    data = request.get_json()
    
    for key in ['title', 'content', 'visibility', 'is_urgent']:
        if key in data:
            if key == 'visibility':
                setattr(notice, key, NoticeVisibility(data[key]))
            else:
                setattr(notice, key, data[key])
    
    db.session.commit()
    return response_format(data=notice.to_dict(include_author=True), message='Notice updated')

@notices_bp.route('/<int:notice_id>', methods=['DELETE'])
@jwt_required()
@role_required('SUPER_ADMIN')
@handle_errors
def delete_notice(notice_id):
    """Delete notice"""
    notice = Notice.query.get_or_404(notice_id)
    db.session.delete(notice)
    db.session.commit()
    
    return response_format(message='Notice deleted')

@notices_bp.route('/urgent', methods=['GET'])
@jwt_required()
@handle_errors
def get_urgent_notices():
    """Get urgent notices only"""
    claims = get_jwt()
    user_role = claims['role']
    
    if user_role == 'STUDENT':
        visible = [NoticeVisibility.ALL, NoticeVisibility.STUDENTS]
    elif user_role == 'FACULTY':
        visible = [NoticeVisibility.ALL, NoticeVisibility.FACULTY]
    else:
        visible = [NoticeVisibility.ALL, NoticeVisibility.ADMIN]
    
    notices = Notice.query.filter(
        Notice.visibility.in_(visible),
        Notice.is_urgent == True
    ).order_by(Notice.created_at.desc()).limit(5).all()
    
    return response_format(data=[n.to_dict(include_author=True) for n in notices])
