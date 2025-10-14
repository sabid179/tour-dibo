from django.conf import settings
from django.db import connection
import base64


class AuthMiddleware:
    """
    Middleware to check if user is logged in via session
    and load user data from database
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check if user_id exists in session
        user_id = request.session.get('user_id')
        
        if user_id:
            try:
                # Use Django's database connection
                cursor = connection.cursor()
                
                # Fetch user data
                cursor.execute("""
                    SELECT id, username, email, name, phone, photo, bio, dob, 
                           blood_group, role, gender, tshirt_size, 
                           identification_no, loyalty_points, is_active
                    FROM users 
                    WHERE id = %s AND is_active = 1
                """, (user_id,))
                
                row = cursor.fetchone()
                
                if row:
                    # Convert tuple to dictionary
                    columns = [col[0] for col in cursor.description]
                    user = dict(zip(columns, row))
                    
                    # Convert photo to base64 if exists
                    if user.get('photo'):
                        user['photo'] = base64.b64encode(user['photo']).decode('utf-8')
                    
                    # Attach user to request
                    request.user_data = user
                    request.is_authenticated = True
                else:
                    # Invalid user_id in session, clear it
                    if 'user_id' in request.session:
                        del request.session['user_id']
                    request.user_data = None
                    request.is_authenticated = False
                
                cursor.close()
                    
            except Exception as e:
                print(f"Auth Middleware Error: {e}")
                request.user_data = None
                request.is_authenticated = False
        else:
            request.user_data = None
            request.is_authenticated = False
        
        response = self.get_response(request)
        return response
