from app import create_app
from models import db, User, Workshop, Enrollment
from datetime import datetime

def seed_database():
    """Create sample users, workshops, and enrollments"""
    
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Create sample students
        student1 = User(
            name='Rahul Kumar',
            email='student@test.com',
            role='student',
            dob=datetime(2004, 1, 15).date()
        )
        student1.set_password('password')
        
        student2 = User(
            name='Priya Singh',
            email='priya@test.com',
            role='student',
            dob=datetime(2005, 3, 20).date()
        )
        student2.set_password('password')
        
        # Create sample instructors
        instructor1 = User(
            name='Rohith Mukthala',
            email='instructor@test.com',
            role='instructor',
            dob=datetime(1990, 5, 10).date(),
            about='Expert in Web Development and Python'
        )
        instructor1.set_password('password')
        
        instructor2 = User(
            name='Aisha Khan',
            email='aisha@test.com',
            role='instructor',
            dob=datetime(1992, 7, 15).date(),
            about='UI/UX Design specialist'
        )
        instructor2.set_password('password')
        
        # Add users to session
        db.session.add(student1)
        db.session.add(student2)
        db.session.add(instructor1)
        db.session.add(instructor2)
        db.session.commit()
        
        # Create sample workshops
        workshop1 = Workshop(
            title='Python for Beginners',
            description='Learn Python programming from scratch with hands-on projects',
            category='Python',
            level='beginner',
            duration='4 hours',
            session_type='recorded',
            video_link='https://example.com/python-basics',
            instructor_id=instructor1.id
        )
        
        workshop2 = Workshop(
            title='Web Development Masterclass',
            description='Complete guide to HTML, CSS, JavaScript and more',
            category='Web Development',
            level='intermediate',
            duration='6 weeks',
            session_type='live',
            instructor_id=instructor1.id
        )
        
        workshop3 = Workshop(
            title='UI/UX Design Fundamentals',
            description='Master the principles of user interface and experience design',
            category='UI/UX',
            level='beginner',
            duration='3 weeks',
            session_type='recorded',
            video_link='https://example.com/ui-ux',
            instructor_id=instructor2.id
        )
        
        workshop4 = Workshop(
            title='Advanced Python',
            description='Deep dive into OOP, decorators, and async programming',
            category='Python',
            level='advanced',
            duration='8 weeks',
            session_type='live',
            instructor_id=instructor1.id
        )
        
        # Add workshops
        db.session.add(workshop1)
        db.session.add(workshop2)
        db.session.add(workshop3)
        db.session.add(workshop4)
        db.session.commit()
        
        # Create sample enrollments
        enrollment1 = Enrollment(
            student_id=student1.id,
            workshop_id=workshop1.id,
            progress=75,
            status='in_progress'
        )
        
        enrollment2 = Enrollment(
            student_id=student1.id,
            workshop_id=workshop2.id,
            progress=30,
            status='enrolled'
        )
        
        enrollment3 = Enrollment(
            student_id=student2.id,
            workshop_id=workshop1.id,
            progress=100,
            status='completed'
        )
        
        enrollment4 = Enrollment(
            student_id=student2.id,
            workshop_id=workshop3.id,
            progress=50,
            status='in_progress'
        )
        
        db.session.add(enrollment1)
        db.session.add(enrollment2)
        db.session.add(enrollment3)
        db.session.add(enrollment4)
        db.session.commit()
        
        print("✓ Database seeded successfully!")
        print("\nTest Credentials:")
        print("Student: student@test.com / password")
        print("Instructor: instructor@test.com / password")

if __name__ == '__main__':
    seed_database()