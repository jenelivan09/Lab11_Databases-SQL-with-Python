import os
from flask import Flask, request, render_template, flash, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "super_secret_key" # Required for flash messages
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure the upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    # Calculations: Check file extension validation
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Mock database and user for demonstration purposes
class MockUser:
    def __init__(self):
        self.id = 1
        self.display_name = "Default User"
        self.image_filename = "default.png"

current_user = MockUser() 

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'POST':
        # Input: Display name input field (text)
        new_name = request.form.get('display_name')
        if new_name:
            current_user.display_name = new_name

        # Input: File upload input
        if 'profile_pic' in request.files:
            file = request.files['profile_pic']
            
            if file and file.filename != '' and allowed_file(file.filename):
                # Calculations: Generate secure filename
                filename = secure_filename(file.filename)
                
                # Calculations: Save image to static uploads directory
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                
                # Calculations: Store image filename in user table (mocked here via current_user.id)
                current_user.image_filename = filename
                
                # Output: Flash message on successful profile update
                flash('Profile successfully updated!', 'success')
                return redirect(url_for('profile'))
            else:
                flash('Invalid file type. Only JPG, JPEG, and PNG are allowed.', 'error')

    # Output: Dashboard view passing the user object
    return render_template('dashboard.html', user=current_user)

if __name__ == '__main__':
    app.run(debug=True)