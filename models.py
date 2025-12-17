from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'student' or 'instructor'
    dob = db.Column(db.Date, nullable=True)
    phone = db.Column(db.String(15), nullable=True)
    about = db.Column(db.Text, nullable=True)
    profile_pic = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    workshops = db.relationship('Workshop', backref='instructor', lazy=True, foreign_keys='Workshop.instructor_id', cascade='all, delete-orphan')
    enrollments = db.relationship('Enrollment', backref='student', lazy=True, cascade='all, delete-orphan')
    ratings = db.relationship('Rating', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.email}>'


class Workshop(db.Model):
    __tablename__ = 'workshops'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    level = db.Column(db.String(50), nullable=False)  # 'beginner', 'intermediate', 'advanced'
    duration = db.Column(db.String(50), nullable=False)  # e.g., '2 hours', '4 weeks'
    session_type = db.Column(db.String(50), nullable=False)  # 'live' or 'recorded'
    
    # EITHER video_link (for YouTube/Vimeo/Zoom links)
    # OR video_file (for pre-recorded videos uploaded on server)
    video_link = db.Column(db.String(500), nullable=True)  # YouTube, Vimeo, or Zoom link
    video_file = db.Column(db.String(255), nullable=True)  # Filename of uploaded video
    
    instructor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    enrollments = db.relationship('Enrollment', backref='workshop', lazy=True, cascade='all, delete-orphan')
    topics = db.relationship('Topic', backref='workshop', lazy=True, cascade='all, delete-orphan')
    ratings = db.relationship('Rating', backref='workshop', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Workshop {self.title}>'
    
    def get_average_rating(self):
        """Get average rating for this workshop"""
        if not self.ratings:
            return 0
        total = sum([r.rating for r in self.ratings])
        return round(total / len(self.ratings), 1)
    
    def is_link(self):
        """Returns True if workshop is a link (YouTube/Vimeo/Zoom)"""
        return self.video_link is not None
    
    def is_uploaded_video(self):
        """Returns True if workshop is pre-recorded video uploaded"""
        return self.video_file is not None


class Enrollment(db.Model):
    __tablename__ = 'enrollments'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshops.id'), nullable=False)
    progress = db.Column(db.Integer, default=0)  # 0-100
    status = db.Column(db.String(50), default='enrolled')  # 'enrolled', 'in_progress', 'completed'
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<Enrollment {self.student_id} -> {self.workshop_id}>'


class Topic(db.Model):
    __tablename__ = 'topics'
    
    id = db.Column(db.Integer, primary_key=True)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshops.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    duration = db.Column(db.String(50), nullable=False)  # e.g., "30 mins", "1 hour"
    order = db.Column(db.Integer, default=1)  # to keep topics in order
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Topic {self.title}>'


class Rating(db.Model):
    __tablename__ = 'ratings'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshops.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)  # 1-5 stars
    comment = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Rating {self.rating} stars>'
    
class Certificate(db.Model):
    __tablename__ = 'certificates'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshops.id'), nullable=False)
    issued_date = db.Column(db.DateTime, default=datetime.utcnow)
    certificate_code = db.Column(db.String(50), unique=True, nullable=False)
    
    # Relationships
    student = db.relationship('User', backref='certificates')
    workshop = db.relationship('Workshop', backref='certificates')
    
    def __repr__(self):
        return f'<Certificate {self.certificate_code}>'
    
    
    
