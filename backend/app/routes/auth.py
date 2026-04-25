"""Authentication routes"""
from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.models.user import User, RoleEnum, db
from app.utils.decorators import response_format, handle_errors

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
@handle_errors
def register():
    """Register a new user - Admin only"""
    data = request.get_json()
    
    if not data.get('email') or not data.get('password') or not data.get('name'):
        return response_format(success=False, message='Missing required fields', status_code=400)
    
    if User.query.filter_by(email=data['email']).first():
        return response_format(success=False, message='Email already exists', status_code=400)
    
    user = User(
        name=data['name'],
        email=data['email'],
        role=RoleEnum(data.get('role', 'STUDENT'))
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    return response_format(
        data=user.to_dict(),
        message='User registered successfully',
        status_code=201
    )

@auth_bp.route('/login', methods=['POST'])
@handle_errors
def login():
    """User login"""
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return response_format(success=False, message='Missing credentials', status_code=400)
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return response_format(success=False, message='Invalid credentials', status_code=401)
    
    if not user.is_active:
        return response_format(success=False, message='Account is inactive', status_code=403)
    
    access_token = create_access_token(
        identity=user.id,
        additional_claims={'role': user.role.value, 'email': user.email}
    )
    
    return response_format(
        data={
            'access_token': access_token,
            'user': user.to_dict(),
        },
        message='Login successful'
    )

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """User logout (client-side removes token)"""
    return response_format(message='Logged out successfully')

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Get current user info"""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return response_format(success=False, message='User not found', status_code=404)
    
    user_data = user.to_dict()
    
    # Add role-specific data
    if user.student:
        user_data['profile'] = user.student.to_dict(include_user=False)
    elif user.faculty:
        user_data['profile'] = user.faculty.to_dict(include_user=False)
    elif user.parent:
        user_data['profile'] = user.parent.to_dict(include_user=False)
    
    return response_format(data=user_data)

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required()
def refresh_token():
    """Refresh access token"""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user or not user.is_active:
        return response_format(success=False, message='User not found', status_code=404)
    
    access_token = create_access_token(
        identity=user.id,
        additional_claims={'role': user.role.value, 'email': user.email}
    )
    
    return response_format(data={'access_token': access_token})

@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()
@handle_errors
def change_password():
    """Change user password"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    user = User.query.get(user_id)
    
    if not user.check_password(data.get('old_password', '')):
        return response_format(success=False, message='Old password is incorrect', status_code=400)
    
    user.set_password(data['new_password'])
    db.session.commit()
    
    return response_format(message='Password changed successfully')
