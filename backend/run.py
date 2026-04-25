"""Flask application entry point"""
import os
from app import create_app, db, migrate

app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Create shell context for flask shell"""
    return {'db': db}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    debug = os.getenv('DEBUG', 'True') == 'True'
    app.run(
        host=os.getenv('FLASK_HOST', '0.0.0.0'),
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=debug
    )
