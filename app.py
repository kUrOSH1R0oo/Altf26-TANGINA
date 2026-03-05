from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = '27a95a254431fb7ad835f155bfa2b71ca6e6e7c69ae434325cfcb21869aaa8ba'  # Change this!

# Configure upload folder for images
UPLOAD_FOLDER = 'static/images'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ========== DUMMY USERS (NO DATABASE) ==========
USERS = {
    "student1": {
        "password": "123",
        "role": "student"
    },
    "instructor1": {
        "password": "123",
        "role": "instructor"
    },
    "admin1": {
        "password": "123",
        "role": "admin"
    }
}

# ========== LOG IN ==========

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('studentNumber')
    password = request.form.get('password')

    user = USERS.get(username)

    if user and user["password"] == password:
        session['logged_in'] = True
        session['username'] = username
        session['role'] = user["role"]

        if user["role"] == "student":
            return redirect(url_for('dashboard'))
        elif user["role"] == "instructor":
            return redirect(url_for('instructor_dashboard'))
        elif user["role"] == "admin":
            return redirect(url_for('admin_dashboard'))

    return redirect(url_for('index'))

# ========== ROUTES ==========
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ========== STUDENT DASHBOARD ROUTES ==========

@app.route('/student/dashboard')
def dashboard():
    if not session.get('logged_in') or session.get('role') != "student":
        return redirect(url_for('index'))
    return render_template('student/dashboard.html')


@app.route('/student/enrollment')
def enrollment():
    """Student enrollment information"""
    return render_template('student/enrollment.html')


@app.route('/student/grades')
def grades():
    """Student grades"""
    return render_template('student/grades.html')


@app.route('/student/courses')
def courses():
    """Student courses"""
    return render_template('student/courses.html')


@app.route('/student/account-info')
def account_info():
    """Student account information"""
    return render_template('student/account_info.html')


@app.route('/student/inbox')
def inbox():
    """Student inbox"""
    if not session.get('logged_in') or session.get('role') != "student":
        return redirect(url_for('index'))
    return render_template('student/inbox.html')


@app.route('/student/compose-message')
def compose_message():
    """Compose new message"""
    return render_template('student/compose_message.html')


@app.route('/student/send-message', methods=['POST'])
def send_message():
    """
    Handle message submission
    TODO: Save message to database
    """
    to = request.form.get('msgTo')
    subject = request.form.get('msgSubject')
    body = request.form.get('msgBody')
    
    # TODO: Save to database
    print(f"Message from {session.get('student_number')} to {to}: {subject}")
    
    return redirect(url_for('compose_message'))

# ========== INSTRUCTOR DASHBOARD ROUTES ==========

@app.route('/instructor/dashboard')
def instructor_dashboard():
    if not session.get('logged_in') or session.get('role') != "instructor":
        return redirect(url_for('index'))
    return render_template('instructor/instructor_dashboard.html')

# ========== ADMIN DASHBOARD ROUTES ==========

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('logged_in') or session.get('role') != "admin":
        return redirect(url_for('index'))
    return render_template('admin/admin_dashboard.html')

# ========== ERROR HANDLERS ==========

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return "Page not found", 404


@app.errorhandler(500)
def internal_server_error(e):
    """Handle 500 errors"""
    return "Internal server error", 500


# ========== RUN APPLICATION ==========

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
