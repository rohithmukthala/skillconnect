import hashlib
from io import BytesIO
from flask import jsonify
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from flask import send_file
from flask import Blueprint, render_template, request, redirect, url_for, jsonify, session
from chatbot import chatbot
from flask_login import login_user, logout_user, login_required, current_user
from models import Rating, db, User, Workshop, Enrollment, Topic, Certificate
from datetime import datetime
import os
from werkzeug.utils import secure_filename

# Create blueprints
# ===== FILE UPLOAD CONFIGURATION =====
UPLOAD_FOLDER = 'static/uploads/profiles'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}

# Create folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    """Check if file has valid image extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ===== VIDEO UPLOAD CONFIGURATION =====
VIDEO_UPLOAD_FOLDER = 'static/uploads/videos'
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
MAX_VIDEO_SIZE = 500 * 1024 * 1024  # 500MB

# Create video folder if it doesn't exist
if not os.path.exists(VIDEO_UPLOAD_FOLDER):
    os.makedirs(VIDEO_UPLOAD_FOLDER)

def allowed_video_file(filename):
    """Check if file has valid video extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_VIDEO_EXTENSIONS

# ===== END FILE UPLOAD CONFIGURATION =====

# Create blueprints
main_bp = Blueprint('main', __name__)
auth_bp = Blueprint('auth', __name__)
student_bp = Blueprint('student', __name__)
instructor_bp = Blueprint('instructor', __name__)

# ===================== MAIN ROUTES =====================

@main_bp.route('/')
def index():
    """Landing page"""
    return render_template('1main.html')

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('2about.html')

@main_bp.route('/module-select')
def module_select():
    """Choose student or instructor"""
    return render_template('3moduleselect.html')

# ===================== AUTHENTICATION ROUTES =====================

@auth_bp.route('/student-register', methods=['GET', 'POST'])
def student_register():
    """Student registration"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user exists
        if User.query.filter_by(email=email).first():
            return render_template('studentregister.html', error='Email already exists')
        
        # Create new student
        user = User(name=name, email=email, role='student')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        return redirect(url_for('auth.student_login'))
    
    return render_template('studentregister.html')

@auth_bp.route('/student-login', methods=['GET', 'POST'])
def student_login():
    """Student login"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email, role='student').first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('student.dashboard'))
        else:
            return render_template('studentlogin.html', error='Invalid email or password')
    
    return render_template('studentlogin.html')

@auth_bp.route('/instructor-register', methods=['GET', 'POST'])
def instructor_register():
    """Instructor registration"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(email=email).first():
            return render_template('instructorregister.html', error='Email already exists')
        
        user = User(name=name, email=email, role='instructor')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        return redirect(url_for('auth.instructor_login'))
    
    return render_template('instructorregister.html')

@auth_bp.route('/instructor-login', methods=['GET', 'POST'])
def instructor_login():
    """Instructor login"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email, role='instructor').first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('instructor.dashboard'))
        else:
            return render_template('instructorlogin.html', error='Invalid email or password')
    
    return render_template('instructorlogin.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """Logout user"""
    logout_user()
    return redirect(url_for('main.index'))

# ===================== STUDENT ROUTES =====================

@student_bp.route('/dashboard')
@login_required
def dashboard():
    """Student dashboard"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    enrollments_count = len(current_user.enrollments)
    workshops_this_month = 0
    
    return render_template('studentdashboard.html', 
                         enrollments_count=enrollments_count,
                         workshops_this_month=workshops_this_month)

@student_bp.route('/workshops')
@login_required
def workshops():
    """Browse all workshops"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    category = request.args.get('category', 'all')
    
    if category == 'all':
        all_workshops = Workshop.query.all()
    else:
        all_workshops = Workshop.query.filter_by(category=category).all()
    
    enrolled_ids = [e.workshop_id for e in current_user.enrollments]
    
    return render_template('studentworkshops.html', 
                         workshops=all_workshops,
                         enrolled_ids=enrolled_ids)

@student_bp.route('/enroll/<int:workshop_id>', methods=['POST'])
@login_required
def enroll_workshop(workshop_id):
    """Enroll in a workshop and redirect based on content type"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    workshop = Workshop.query.get(workshop_id)
    if not workshop:
        return redirect(url_for('student.workshops'))
    
    # Check if already enrolled
    existing = Enrollment.query.filter_by(
        student_id=current_user.id,
        workshop_id=workshop_id
    ).first()
    
    if not existing:
        # Create enrollment
        enrollment = Enrollment(student_id=current_user.id, workshop_id=workshop_id)
        db.session.add(enrollment)
        db.session.commit()
    
    # WORKFLOW 1: If it's a LINK (YouTube/Vimeo/Zoom)
    if workshop.is_link():
        return redirect(workshop.video_link)
    
    # WORKFLOW 2: If it's an UPLOADED VIDEO
    elif workshop.is_uploaded_video():
        return redirect(url_for('student.watch_video', workshop_id=workshop_id))
    
    # If neither, go back to workshops
    else:
        return redirect(url_for('student.workshops'))

@student_bp.route('/watch/<int:workshop_id>')
@login_required
def watch_video(workshop_id):
    """Watch pre-recorded video (uploaded on server)"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    workshop = Workshop.query.get(workshop_id)
    if not workshop:
        return redirect(url_for('student.workshops'))
    
    # Check if student is enrolled
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id,
        workshop_id=workshop_id
    ).first()
    
    if not enrollment:
        return redirect(url_for('student.workshops'))
    
    # Check if video file exists in database
    if not workshop.video_file:
        return redirect(url_for('student.my_courses'))
    
    # NEW: Verify the video file actually exists on disk
    video_path = os.path.join(VIDEO_UPLOAD_FOLDER, workshop.video_file)
    if not os.path.exists(video_path):
        return redirect(url_for('student.my_courses'))
    
    # Get student's rating if exists
    existing_rating = Rating.query.filter_by(
        student_id=current_user.id,
        workshop_id=workshop_id
    ).first()
    
    return render_template('videoplayer.html', 
                         workshop=workshop,
                         enrollment=enrollment,
                         existing_rating=existing_rating)

@student_bp.route('/submit-rating', methods=['POST'])
@login_required
def submit_rating():
    """Submit a rating for a workshop"""
    if current_user.role != 'student':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    data = request.get_json()
    workshop_id = data.get('workshop_id')
    rating = data.get('rating')
    comment = data.get('comment', '')
    
    # Validate rating
    if not rating or rating < 1 or rating > 5:
        return jsonify({'success': False, 'message': 'Invalid rating'}), 400
    
    # Check if already rated
    existing = Rating.query.filter_by(
        student_id=current_user.id,
        workshop_id=workshop_id
    ).first()
    
    if existing:
        # Update existing rating
        existing.rating = rating
        existing.comment = comment
        existing.created_at = datetime.utcnow()
    else:
        # Create new rating
        new_rating = Rating(
            student_id=current_user.id,
            workshop_id=workshop_id,
            rating=rating,
            comment=comment
        )
        db.session.add(new_rating)
    
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Rating submitted'})

@student_bp.route('/my-courses')
@login_required
def my_courses():
    """Student's enrolled courses - ONLY show enrolled courses"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    # Get all enrollments for this student
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    
    # Create list with workshop and enrollment data
    my_courses = []
    for enrollment in enrollments:
        my_courses.append({
            'enrollment': enrollment,
            'workshop': enrollment.workshop,
            'instructor': enrollment.workshop.instructor
        })
    
    return render_template('studentmycourses.html', my_courses=my_courses)

@student_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """Student profile - with file upload"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        # Step 1: Update basic text information
        current_user.name = request.form.get('fullName', current_user.name)
        current_user.dob = request.form.get('dob', current_user.dob)
        current_user.phone = request.form.get('phone', current_user.phone)
        current_user.about = request.form.get('about', current_user.about)
        
        # Step 2: Handle profile picture upload
        if 'profilePic' in request.files:
            file = request.files['profilePic']
            
            # Check if file exists and has valid name and extension
            if file and file.filename != '' and allowed_file(file.filename):
                # Create safe filename: user_123_photo.jpg
                filename = secure_filename(f"user_{current_user.id}_{file.filename}")
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                
                # Save file to disk
                file.save(filepath)
                
                # Step 3: Delete old profile picture if exists
                if current_user.profile_pic:
                    old_path = os.path.join(UPLOAD_FOLDER, current_user.profile_pic)
                    if os.path.exists(old_path):
                        os.remove(old_path)
                
                # Step 4: Save filename in database
                current_user.profile_pic = filename
        
        # Save everything to database
        current_user.updated_at = datetime.utcnow()
        db.session.commit()
        
        # Redirect back to profile page to show updated data
        return redirect(url_for('student.profile'))
    
    # GET request - show profile page
    return render_template('studentprofile.html', user=current_user)
@student_bp.route('/certificates')
@login_required
def certificates():
    """View all student's certificates"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    # Get all certificates for this student
    certificates = Certificate.query.filter_by(student_id=current_user.id).all()
    
    return render_template('studentcertificates.html', certificates=certificates)


@student_bp.route('/certificate/<int:certificate_id>')
@login_required
def view_certificate(certificate_id):
    """View individual certificate"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    certificate = Certificate.query.get(certificate_id)
    
    if not certificate or certificate.student_id != current_user.id:
        return redirect(url_for('student.certificates'))
    
    return render_template('certificateview.html', certificate=certificate)


@student_bp.route('/certificate/<int:certificate_id>/download')
@login_required
def download_certificate(certificate_id):
    """Download certificate as PDF"""
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    
    certificate = Certificate.query.get(certificate_id)
    
    if not certificate or certificate.student_id != current_user.id:
        return redirect(url_for('student.certificates'))
    
    # Create PDF
    pdf_buffer = BytesIO()
    doc = SimpleDocTemplate(pdf_buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=36,
        textColor=colors.HexColor('#ffc107'),
        spaceAfter=30,
        alignment=1
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#000c24'),
        spaceAfter=20
    )
    
    normal_style = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#333333'),
        spaceAfter=10
    )
    
    # Build PDF content
    content = []
    
    # Title
    content.append(Spacer(1, 0.5*inch))
    content.append(Paragraph("CERTIFICATE OF COMPLETION", title_style))
    content.append(Spacer(1, 0.3*inch))
    
    # Message
    content.append(Paragraph(
        "This is to certify that",
        normal_style
    ))
    content.append(Spacer(1, 0.2*inch))
    
    # Student name (large)
    content.append(Paragraph(
        f"<b>{certificate.student.name}</b>",
        ParagraphStyle('StudentName', parent=styles['Normal'], fontSize=24, textColor=colors.HexColor('#ffc107'), alignment=1)
    ))
    content.append(Spacer(1, 0.2*inch))
    
    # Has successfully completed
    content.append(Paragraph(
        "has successfully completed the workshop",
        normal_style
    ))
    content.append(Spacer(1, 0.2*inch))
    
    # Workshop name (large)
    content.append(Paragraph(
        f"<b>{certificate.workshop.title}</b>",
        ParagraphStyle('WorkshopName', parent=styles['Normal'], fontSize=18, textColor=colors.HexColor('#ff9800'), alignment=1)
    ))
    content.append(Spacer(1, 0.3*inch))
    
    # Details
    content.append(Paragraph(
        f"<b>Certificate Code:</b> {certificate.certificate_code}",
        normal_style
    ))
    
    content.append(Paragraph(
        f"<b>Issued Date:</b> {certificate.issued_date.strftime('%d %B %Y')}",
        normal_style
    ))
    
    content.append(Paragraph(
        f"<b>Instructor:</b> {certificate.workshop.instructor.name}",
        normal_style
    ))
    
    content.append(Spacer(1, 0.5*inch))
    
    # Footer
    content.append(Paragraph(
        "SkillConnect | Professional Learning Platform",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=10, textColor=colors.grey, alignment=1)
    ))
    
    # Build PDF
    doc.build(content)
    pdf_buffer.seek(0)
    
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f"Certificate_{certificate.certificate_code}.pdf"
    )

# ===================== INSTRUCTOR ROUTES =====================

@instructor_bp.route('/dashboard')
@login_required
def dashboard():
    """Instructor dashboard"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    workshops_count = len(current_user.workshops)
    total_students = 0
    
    for workshop in current_user.workshops:
        total_students += len(workshop.enrollments)
    
    return render_template('instructordashboard.html',
                         workshops_count=workshops_count,
                         total_students=total_students)

@instructor_bp.route('/workshops')
@login_required
def workshops():
    """Manage instructor's workshops"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    workshops = current_user.workshops
    return render_template('instructorworkshops.html', workshops=workshops)

@instructor_bp.route('/workshops/create', methods=['POST'])
@login_required
def create_workshop():
    """Create new workshop with video link OR uploaded video"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    title = request.form.get('title')
    description = request.form.get('description')
    category = request.form.get('category')
    level = request.form.get('level')
    duration = request.form.get('duration')
    session_type = request.form.get('session_type')
    video_link = request.form.get('video_link', '').strip()
    
    # Handle video link
    if video_link and not video_link.startswith(('http://', 'https://')):
        video_link = 'https://' + video_link
    
    # Handle video file upload
    video_file = None
    if 'video_file' in request.files:
        file = request.files['video_file']
        
        if file and file.filename != '' and allowed_video_file(file.filename):
            # Create safe filename with instructor ID and timestamp
            filename = secure_filename(f"video_{current_user.id}_{int(datetime.utcnow().timestamp())}_{file.filename}")
            filepath = os.path.join(VIDEO_UPLOAD_FOLDER, filename)
            
            # Save file
            file.save(filepath)
            video_file = filename
    
    # Create workshop
    workshop = Workshop(
        title=title,
        description=description,
        category=category,
        level=level,
        duration=duration,
        session_type=session_type,
        video_link=video_link if video_link else None,
        video_file=video_file if video_file else None,
        instructor_id=current_user.id
    )
    
    db.session.add(workshop)
    db.session.commit()
    
    # Get topics from form
    topic_count = 0
    for key in request.form.keys():
        if key.startswith('topic_title_'):
            topic_count += 1
    
    for i in range(1, topic_count + 1):
        topic_title = request.form.get(f'topic_title_{i}')
        topic_duration = request.form.get(f'topic_duration_{i}')
        
        if topic_title and topic_duration:
            topic = Topic(
                workshop_id=workshop.id,
                title=topic_title,
                duration=topic_duration,
                order=i
            )
            db.session.add(topic)
    
    db.session.commit()
    
    return redirect(url_for('instructor.workshops'))

@instructor_bp.route('/students')
@login_required
def students():
    """View enrolled students"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    # Get all workshops by this instructor
    my_workshops = Workshop.query.filter_by(instructor_id=current_user.id).all()
    
    # Organize by workshop with enrollments
    workshops_with_students = []
    for workshop in my_workshops:
        workshop_enrollments = Enrollment.query.filter_by(workshop_id=workshop.id).all()
        workshops_with_students.append({
            'workshop': workshop,
            'enrollments': workshop_enrollments
        })
     # PROBLEM: Missing return statement below!
    return render_template('instructorstudent.html', 
                         workshops_with_students=workshops_with_students)
@instructor_bp.route('/mark-complete/<int:enrollment_id>', methods=['POST'])
@login_required
def mark_complete(enrollment_id):
    """Mark student enrollment as complete and issue certificate"""
    if current_user.role != 'instructor':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    enrollment = Enrollment.query.get(enrollment_id)
    
    if not enrollment:
        return jsonify({'success': False, 'message': 'Enrollment not found'}), 404
    
    # Verify instructor owns this workshop
    if enrollment.workshop.instructor_id != current_user.id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    try:
        # Mark as completed
        enrollment.status = 'completed'
        enrollment.progress = 100
        enrollment.completed_at = datetime.utcnow()
        
        # Generate unique certificate code
        cert_code = hashlib.md5(
            f"{enrollment.student_id}{enrollment.workshop_id}{datetime.utcnow().timestamp()}".encode()
        ).hexdigest()[:10].upper()
        
        # Create certificate
        certificate = Certificate(
            student_id=enrollment.student_id,
            workshop_id=enrollment.workshop_id,
            certificate_code=cert_code
        )
        
        # Save to database
        db.session.add(certificate)
        db.session.commit()
        
        return jsonify({
            'success': True, 
            'message': 'Student marked as complete and certificate issued',
            'certificate_id': certificate.id
        })
    
    except Exception as e:
        db.session.rollback()
        print(f"Error: {str(e)}")
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@instructor_bp.route('/reviews')
@login_required
def reviews():
    """View all reviews/ratings for instructor's workshops"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    # Get all workshops by this instructor
    my_workshops = Workshop.query.filter_by(instructor_id=current_user.id).all()
    
    # Get all ratings for these workshops
    workshops_with_reviews = []
    
    for workshop in my_workshops:
        # Get all ratings for this workshop
        ratings = Rating.query.filter_by(workshop_id=workshop.id).all()
        
        if ratings:  # Only add if there are ratings
            workshops_with_reviews.append({
                'workshop': workshop,
                'ratings': ratings,
                'average_rating': workshop.get_average_rating(),
                'total_reviews': len(ratings)
            })
    
    return render_template('instructorreviews.html', 
                         workshops_with_reviews=workshops_with_reviews)

@instructor_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """Instructor profile - with file upload"""
    if current_user.role != 'instructor':
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        # Step 1: Update basic text information
        current_user.name = request.form.get('fullName', current_user.name)
        current_user.dob = request.form.get('dob', current_user.dob)
        current_user.phone = request.form.get('phone', current_user.phone)
        current_user.about = request.form.get('about', current_user.about)
        
        # Step 2: Handle profile picture upload
        if 'profilePic' in request.files:
            file = request.files['profilePic']
            
            # Check if file exists and has valid name and extension
            if file and file.filename != '' and allowed_file(file.filename):
                # Create safe filename: user_123_photo.jpg
                filename = secure_filename(f"user_{current_user.id}_{file.filename}")
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                
                # Save file to disk
                file.save(filepath)
                
                # Step 3: Delete old profile picture if exists
                if current_user.profile_pic:
                    old_path = os.path.join(UPLOAD_FOLDER, current_user.profile_pic)
                    if os.path.exists(old_path):
                        os.remove(old_path)
                
                # Step 4: Save filename in database
                current_user.profile_pic = filename
        
        # Save everything to database
        current_user.updated_at = datetime.utcnow()
        db.session.commit()
        
        # Redirect back to profile page to show updated data
        return redirect(url_for('instructor.profile'))
    
    # GET request - show profile page
    return render_template('instructorprofile.html', user=current_user)

# ===== CHATBOT ROUTE =====

@main_bp.route('/chatbot')
def chatbot_page():
    """Chatbot page"""
    return render_template('chatbot.html')

@main_bp.route('/api/chat', methods=['POST'])
def chat_api():
    """API endpoint for chatbot"""
    data = request.get_json()
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get bot response
    bot_response = chatbot.get_response(user_message)
    
    return jsonify({
        'success': True,
        'message': user_message,
        'response': bot_response
    })