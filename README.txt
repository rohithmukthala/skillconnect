================================================================================
                          SKILLCONNECT PROJECT
                     A Skill-Sharing Platform
================================================================================

PROJECT OVERVIEW
================================================================================
SkillConnect is a web-based platform that connects instructors and students 
to facilitate skill-sharing and learning. The platform allows instructors to 
create and manage workshops/courses, and enables students to enroll, learn, 
and earn certificates.

KEY FEATURES
================================================================================
- User Authentication: Separate login/registration for students and instructors
- Dashboard: Personalized dashboards for both students and instructors
- Workshops/Courses: Instructors can create and manage workshops
- Video Content: Support for video-based learning materials
- Module Selection: Students can select from available modules
- Student Progress: Track course enrollment and completion
- Certificates: Generate and view certificates upon course completion
- User Profiles: View and manage user profiles
- Reviews & Ratings: Students can review instructor workshops

PROJECT STRUCTURE
================================================================================
app.py                    - Main Flask application entry point
config.py                 - Configuration settings and environment variables
models.py                 - Database models (User, Workshop, Certificate, etc.)
routes.py                 - Application routes and blueprints
seed_data.py              - Script to populate initial data
requirements.txt          - Python dependencies
static/                   - Static files (CSS, JavaScript, images)
  uploads/                - User-uploaded files
    profiles/             - Profile pictures
    videos/               - Course videos
templates/                - HTML templates for all pages

TEMPLATES
================================================================================
1main.html                - Main/home page
2about.html               - About page
3moduleselect.html        - Module selection page
studentlogin.html         - Student login page
studentregister.html      - Student registration page
studentdashboard.html     - Student dashboard
studentmycourses.html     - Student enrolled courses
studentcertificates.html  - Student certificates view
studentprofile.html       - Student profile
studentworkshops.html     - Available workshops for students
instructorlogin.html      - Instructor login page
instructorregister.html   - Instructor registration page
instructordashboard.html  - Instructor dashboard
instructorprofile.html    - Instructor profile
instructorworkshops.html  - Instructor's created workshops
instructorstudent.html    - Instructor's student list
instructorreviews.html    - Instructor's reviews
videoplayer.html          - Video player for course content
workshopdetail.html       - Workshop/course detail page
certificateview.html      - Certificate viewing page

INSTALLATION & SETUP
================================================================================

1. PREREQUISITES
   - Python 3.8 or higher
   - MySQL Server installed and running
   - pip (Python package manager)

2. CLONE/DOWNLOAD PROJECT
   Extract the project to your desired location

3. INSTALL DEPENDENCIES
   Open terminal/command prompt in project directory and run:
   
   pip install -r requirements.txt

4. CONFIGURE DATABASE
   Create a MySQL database:
   
   mysql -u root -p
   CREATE DATABASE skillconnect;
   
   Update .env file with your database credentials:
   MYSQL_USER=your_username
   MYSQL_PASSWORD=your_password
   MYSQL_HOST=localhost
   MYSQL_DB=skillconnect

5. INITIALIZE DATABASE (Optional)
   To seed initial data, run:
   
   python seed_data.py

6. RUN THE APPLICATION
   Start the Flask development server:
   
   python app.py
   
   The application will be accessible at: http://localhost:5000

DEPENDENCIES
================================================================================
- Flask==2.3.3              - Web framework
- Flask-SQLAlchemy==3.0.5   - ORM for database operations
- Flask-Login==0.6.2        - User session management
- Flask-Bcrypt==1.0.1       - Password hashing
- PyMySQL==1.1.0            - MySQL database driver
- python-dotenv==1.0.0      - Environment variable management
- Werkzeug==2.3.7           - WSGI utility library

APPLICATION FLOW
================================================================================

FOR STUDENTS:
1. Register/Login at student login page
2. View available workshops on dashboard
3. Select and enroll in workshops
4. Watch video content and complete modules
5. View enrolled courses and progress
6. Download certificates upon completion
7. View reviews and ratings

FOR INSTRUCTORS:
1. Register/Login at instructor login page
2. Access instructor dashboard
3. Create and manage workshops
4. Upload course content and videos
5. Manage enrolled students
6. View student progress and reviews
7. Manage profile and workshop details

USAGE INSTRUCTIONS
================================================================================

STARTING THE APPLICATION:
1. Open terminal/command prompt
2. Navigate to project directory
3. Run: python app.py
4. Open browser and go to http://localhost:5000

ACCESSING THE PLATFORM:
- Main Page: http://localhost:5000/
- Student Login: http://localhost:5000/studentlogin
- Instructor Login: http://localhost:5000/instructorlogin

CREATING ACCOUNTS:
1. Click on "Register" or "Sign Up"
2. Select user type (Student/Instructor)
3. Fill in required information
4. Verify email (if enabled)
5. Login with credentials

ENVIRONMENT VARIABLES (.env file)
================================================================================
Create a .env file in the project root with the following:

FLASK_SECRET_KEY=your-secret-key-here
MYSQL_USER=root
MYSQL_PASSWORD=your-password
MYSQL_HOST=localhost
MYSQL_DB=skillconnect

DATABASE SCHEMA
================================================================================
Main tables include:
- users           - User accounts and authentication
- workshops       - Course/workshop listings
- enrollments     - Student course enrollments
- certificates    - Student certificates
- reviews         - Student reviews and ratings
- modules         - Course modules and content
- videos          - Video content records

TROUBLESHOOTING
================================================================================

1. DATABASE CONNECTION ERROR
   - Ensure MySQL server is running
   - Verify credentials in .env file
   - Check database name matches MYSQL_DB

2. PORT 5000 ALREADY IN USE
   - Modify port in app.py: app.run(port=5001)
   - Or kill the process using port 5000

3. MISSING DEPENDENCIES
   - Run: pip install -r requirements.txt
   - Verify installation: pip list

4. STATIC FILES NOT LOADING
   - Clear browser cache
   - Verify static/ folder exists
   - Check file paths in templates

SECURITY NOTES
================================================================================
- Change FLASK_SECRET_KEY in production
- Use environment variables for sensitive data
- Never commit .env file to version control
- Use HTTPS in production
- Implement proper input validation
- Use strong passwords for database access
- Regularly backup the database

FUTURE ENHANCEMENTS
================================================================================
- Email notifications
- Advanced search functionality
- Payment integration
- Real-time chat/messaging
- Discussion forums
- API endpoint documentation
- Mobile application
- Advanced analytics and reporting

SUPPORT & CONTACT
================================================================================
For issues or questions, please refer to the project documentation
or contact the development team.

VERSION HISTORY
================================================================================
Version 1.0 - Initial Release (2025)
- User authentication system
- Workshop management
- Video content support
- Certificate generation
- Review system

================================================================================
Last Updated: November 2, 2025
================================================================================
