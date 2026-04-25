"""Utility decorators and helpers"""
from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt
from app.models.user import RoleEnum

def response_format(success=True, data=None, message='', status_code=200):
    """Format API response"""
    response = {
        'success': success,
        'message': message,
    }
    if data is not None:
        response['data'] = data
    return jsonify(response), status_code

def role_required(*roles):
    """Decorator to check user role"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            user_role = claims.get('role')
            
            if user_role not in [role.value if isinstance(role, RoleEnum) else role for role in roles]:
                return response_format(
                    success=False,
                    message='Insufficient permissions',
                    status_code=403
                )
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def handle_errors(fn):
    """Decorator for error handling"""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except ValueError as e:
            return response_format(success=False, message=str(e), status_code=400)
        except Exception as e:
            return response_format(success=False, message=str(e), status_code=500)
    return wrapper
